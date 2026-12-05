"""Exercise the installed project-relative entry in fresh CLI processes."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from install_skill import install
from test_portable_deployment import snapshot


class CompanionCliTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.cli = install(self.root / "installed runtime") / "scripts/memory.py"
        self.repo = self.root / "project"
        self.nested = self.repo / "src"
        self.nested.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.field = self.repo / "sujiben/field"
        self.cursor = self.root / "session.json"

    def command(self, *args, cwd=None, body=None, check=True, env=None):
        return subprocess.run([sys.executable, "-I", str(self.cli), *map(str, args)],
                              cwd=cwd or self.nested, input=body, text=True,
                              capture_output=True, check=check, env=env)

    def notebook(self, *args, **kwargs):
        return json.loads(self.command("notebook", *args, **kwargs).stdout)

    def test_installed_worktree_discovery_first_write_restart_and_source(self):
        (self.repo / "guide.txt").write_text("Original rule.\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", "guide.txt"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=Test", "-c",
                        "user.email=test@example.invalid", "-c", "commit.gpgSign=false",
                        "commit", "-qm", "rule"], check=True)

        missing = self.command("notebook", "encounter", "--cursor-file", self.cursor, check=False)
        self.assertEqual(missing.returncode, 2)
        self.assertIn("notebook init", missing.stderr)
        self.assertFalse(self.field.parent.exists())
        self.assertFalse(self.cursor.exists())
        receipt = self.notebook("init")
        self.assertEqual((receipt["status"], receipt["field"]), ("created", str(self.field)))
        self.assertEqual(receipt["next"], ["notebook", "--project", str(self.repo), "encounter"])
        source = self.command("notebook", "source", "--at", "guide.txt#L1").stdout
        self.assertIn("1\tOriginal rule.", source)

        page = self.notebook("encounter", env=dict(os.environ, TMPDIR=str(self.root)))
        cursor = Path(page["cursor_file"])
        self.assertTrue(cursor.is_absolute() and cursor.is_file())
        self.assertNotIn("prepare_write_argv", page)
        self.addCleanup(cursor.unlink, missing_ok=True)

        def encounter(*args, **kwargs):
            return self.notebook("encounter", "--cursor-file", cursor, *args, **kwargs)

        candidate, = page["candidates"]
        self.assertIn("notebook encounter CANDIDATE_ID", page["select_hint"])
        missing_version = self.command("notebook", "source", "--id", candidate["id"], check=False)
        self.assertEqual(missing_version.returncode, 2)
        self.assertIn("no saved Statement version", missing_version.stderr)
        self.assertIn("locality items[].id", missing_version.stderr)
        self.assertNotIn("Traceback", missing_version.stderr)
        local = encounter(candidate["id"], cwd=self.repo)
        self.assertEqual(local["cursor_file"], page["cursor_file"])
        self.assertNotIn("select_hint", local)
        self.assertFalse(local["write_prepared"])
        self.assertEqual(local["cells"], [])
        prepared = subprocess.run(local["prepare_write_argv"], cwd=self.root,
                                  text=True, capture_output=True, check=True)
        local = json.loads(prepared.stdout)
        self.assertEqual(local["cursor_file"], str(cursor))
        self.assertTrue(local["write_prepared"])
        self.assertNotIn("prepare_write_argv", local)
        target = next(cell for cell in local["cells"] if cell["at_focus"])
        version_id = "surface:0:0:0"
        result = encounter("--new", target["id"], "--id", version_id, "--cite", "guide.txt#L1",
                           body="Interpretation of the original rule.")
        self.assertEqual(result["cell"], local["entry"])
        self.assertFalse(cursor.exists())
        self.assertNotIn("cursor_file", result)
        self.assertEqual(self.notebook("init")["status"], "existing")
        page = encounter(cwd=self.repo)
        self.assertIn("items[].id", page["select_hint"])
        reopened = encounter(page["candidates"][0]["id"], cwd=self.repo)
        self.assertEqual((reopened["entry"], reopened["items"][0]["id"]), (local["entry"], version_id))
        self.assertEqual(encounter("--recall", version_id)["effect"], "recall")
        (self.repo / "guide.txt").write_text("Uncommitted edit.\n", encoding="utf-8")
        pinned = self.command("notebook", "--project", self.repo, "source", "--id", version_id,
                              cwd=self.root).stdout
        self.assertEqual(source, pinned)
        for provider in ("--repo", "--snapshot"):
            missing_source = self.command("notebook", "source", "--id", version_id, provider,
                                          self.root / "absent source", check=False)
            self.assertEqual(missing_source.returncode, 2)
            self.assertIn("could not read its pinned source", missing_source.stderr)
            self.assertNotIn("no saved Statement version", missing_source.stderr)
        legacy = self.command("project", "--field", self.field, "show", version_id)
        self.assertEqual(json.loads(legacy.stdout)["sources"], [source.splitlines()[0]])

    def test_linked_worktree_keeps_project_source_and_independent_sessions(self):
        def git(repo, *args):
            return subprocess.run(["git", "-C", str(repo), "-c", "user.name=Test", "-c",
                                   "user.email=test@example.invalid", "-c", "commit.gpgSign=false",
                                   *map(str, args)], text=True, capture_output=True, check=True).stdout.strip()

        (self.repo / "guide.txt").write_text("Main worktree rule.\n", encoding="utf-8")
        git(self.repo, "add", "guide.txt")
        git(self.repo, "commit", "-qm", "main rule")
        main_head = git(self.repo, "rev-parse", "HEAD")
        linked = self.root / "linked project"
        git(self.repo, "worktree", "add", "-q", "-b", "linked", linked)
        (linked / "guide.txt").write_text("Linked worktree rule.\n", encoding="utf-8")
        git(linked, "commit", "-qam", "linked rule")
        linked_head = git(linked, "rev-parse", "HEAD")
        self.assertNotEqual(main_head, linked_head)
        nested = linked / "src"
        nested.mkdir()
        self.assertEqual(self.notebook("init")["field"], str(self.field))
        receipt = self.notebook("init", cwd=nested)
        linked_field = linked / "sujiben/field"
        self.assertEqual((receipt["project"], receipt["field"]), (str(linked), str(linked_field)))

        env = dict(os.environ, TMPDIR=str(self.root))
        first = self.notebook("encounter", cwd=nested, env=env)
        second = self.notebook("--project", linked, "encounter", cwd=self.root, env=env)
        a, b = Path(first["cursor_file"]), Path(second["cursor_file"])
        self.assertNotEqual(a, b)
        for cursor in (a, b):
            self.assertEqual(json.loads(cursor.read_text())["field"], str(linked_field))
        before_b = b.read_bytes()
        local = self.notebook("--project", linked, "encounter", first["candidates"][0]["id"],
                              "--cursor-file", a, cwd=self.root)
        prepared = subprocess.run(local["prepare_write_argv"], cwd=self.root,
                                  text=True, capture_output=True, check=True)
        local = json.loads(prepared.stdout)
        self.assertEqual(local["cursor_file"], str(a))
        self.assertTrue(local["write_prepared"])
        target = next(cell for cell in local["cells"] if cell["at_focus"])
        self.notebook("--project", linked, "encounter", "--cursor-file", a,
                      "--new", target["id"], "--id", "linked.v1", "--cite", "guide.txt#L1",
                      cwd=self.root, body="This project follows the linked worktree rule.")
        self.assertFalse(a.exists())
        self.assertEqual(b.read_bytes(), before_b)
        statement = self.notebook("--project", linked, "show", "linked.v1", cwd=self.root)
        self.assertEqual(statement["sources"], [f"{linked_head}:guide.txt#L1"])
        (linked / "guide.txt").write_text("Uncommitted edit.\n", encoding="utf-8")
        source = self.command("notebook", "--project", linked, "source", "--id", "linked.v1",
                              cwd=self.root).stdout
        self.assertEqual(source, f"{linked_head}:guide.txt#L1\n1\tLinked worktree rule.\n")

        wrong = self.command("notebook", "--project", self.repo, "encounter", "--cursor-file", b,
                             cwd=self.root, check=False)
        self.assertEqual(wrong.returncode, 2)
        self.assertIn("cursor belongs to another field", wrong.stderr)
        self.assertEqual(b.read_bytes(), before_b)
        # The old empty-cell choice is unavailable after another session fills it.
        stale = self.command("notebook", "--project", linked, "encounter", second["candidates"][0]["id"],
                             "--cursor-file", b, cwd=self.root, check=False)
        self.assertEqual(stale.returncode, 2)
        self.assertEqual(b.read_bytes(), before_b)
        refreshed = self.notebook("--project", linked, "encounter", "--cursor-file", b, cwd=self.root)
        local = self.notebook("--project", linked, "encounter", refreshed["candidates"][0]["id"],
                              "--cursor-file", b, cwd=self.root)
        self.assertIn("linked.v1", {item["id"] for item in local["items"]})
        main = self.notebook("encounter", env=env)
        self.assertEqual(main["kind"], "physical")
        self.assertTrue(all(candidate["native_atoms"] == 0 for candidate in main["candidates"]))

    def test_session_receipts_are_independent_and_failed_starts_leave_no_cursor(self):
        self.notebook("init")
        sessions = self.root / "sessions"
        sessions.mkdir()
        env = dict(os.environ, TMPDIR=str(sessions))
        for args in (["next"], ["--restart"], ["--ascend"], ["--descend", "cell"],
                     ["--recall", "rule.v1"], ["--none"], ["--read-only", "--pressure"]):
            with self.subTest(args=args):
                failed = self.command("notebook", "encounter", *args, check=False, env=env)
                self.assertEqual(failed.returncode, 2)
                self.assertEqual(list(sessions.iterdir()), [])
        receipts = [self.notebook("encounter", env=env)["cursor_file"] for _ in range(2)]
        self.assertNotEqual(receipts[0], receipts[1])
        self.assertEqual(set(sessions.iterdir()), {Path(name) for name in receipts})
        explicit = self.notebook("encounter", "--cursor-file", "explicit.json")
        self.assertEqual(explicit["cursor_file"], str(self.nested / "explicit.json"))
        for alias in ("project", "em"):
            legacy = self.command(alias, "--field", self.field, "encounter", check=False)
            self.assertEqual(legacy.returncode, 2)
            self.assertIn("--cursor-file", legacy.stderr)

    def test_keeps_existing_native_field_and_refuses_partial_or_unknown_location(self):
        self.command("project", "--field", self.field, "encounter", "--cursor-file", self.cursor)
        before = {p: p.read_bytes() for p in self.field.rglob("*") if p.is_file()}
        self.assertEqual(self.notebook("init")["status"], "existing")
        self.assertEqual(before, {p: p.read_bytes() for p in self.field.rglob("*") if p.is_file()})
        other = self.root / "other"
        field = other / "sujiben/field"
        field.mkdir(parents=True)
        marker = field / "other content"
        marker.write_bytes(b"keep")
        for op in (["init"], ["encounter", "--cursor-file", self.cursor]):
            failure = self.command("notebook", "--project", other, *op, check=False)
            self.assertEqual(failure.returncode, 2)
            self.assertIn("native Core state missing", failure.stderr)
        self.assertEqual([marker], list(field.iterdir()))
        self.assertEqual(marker.read_bytes(), b"keep")
        typo = self.root / "typo"
        self.assertEqual(self.command("notebook", "--project", typo, "init", check=False).returncode, 2)
        self.assertFalse(typo.exists())

    def test_parallel_init_publishes_one_complete_field(self):
        with ThreadPoolExecutor(max_workers=3) as workers:
            receipts = list(workers.map(lambda _: self.notebook("init"), range(3)))
        self.assertEqual(sorted(row["status"] for row in receipts), ["created", "existing", "existing"])
        self.assertEqual(list(self.field.parent.iterdir()), [self.field])
        page = self.notebook("encounter", "--cursor-file", self.cursor)
        self.assertEqual(page["kind"], "physical")

    def test_non_git_project_uses_explicit_source_and_keeps_project_scope(self):
        notes = self.root / "plain project"
        notes.mkdir()
        provider = snapshot(self.root / "sources")
        with self.subTest("plain directory requires a project root"):
            result = self.command("notebook", "init", cwd=notes, check=False)
            self.assertEqual(result.returncode, 2)
            self.assertIn("--project", result.stderr)
        self.assertEqual(self.notebook("--project", notes, "init")["project"], str(notes))
        request = ["notebook", "--project", notes, "source", "--at", "notes/policy.md#L1"]
        failure = self.command(*request, check=False)
        self.assertEqual(failure.returncode, 2)
        self.assertIn("--repo or --snapshot", failure.stderr)
        output = self.command(*request, "--snapshot", provider).stdout
        self.assertIn("1\t原文保留。", output)
        self.assertFalse(self.field.exists())


if __name__ == "__main__":
    unittest.main()
