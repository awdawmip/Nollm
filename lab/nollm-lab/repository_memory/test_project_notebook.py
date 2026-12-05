"""Installed notebook regressions for source windows and project separation."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from install_skill import install
from nollm_access import EXPERIMENTAL_MULTILAYER_WRITE_POLICY_ID, FileHandleStore
from project_memory import save_statement


class ProjectNotebookTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.cli = install(self.root / "runtime") / "scripts/memory.py"
        self.repo = self.make_source("project A", "Original evidence.\nCondition A.\n")
        self.field = self.repo / "sujiben/field"
        self.cursor = self.root / "session-a.json"

    def git(self, repo, *args):
        return subprocess.check_output([
            "git", "-C", str(repo), "-c", "user.name=Test",
            "-c", "user.email=test@example.invalid", "-c", "commit.gpgSign=false", *args,
        ], text=True).strip()

    def make_source(self, name, text):
        repo = self.root / name
        (repo / "nested directory").mkdir(parents=True)
        self.git(repo, "init", "-q")
        self.commit_source(repo, text)
        return repo

    def commit_source(self, repo, text):
        (repo / "README.md").write_text(text, encoding="utf-8")
        self.git(repo, "add", "README.md")
        self.git(repo, "commit", "-qm", "source fixture")
        return self.git(repo, "rev-parse", "HEAD")

    def command(self, *args, field=None, cwd=None, body=None, check=True, as_json=True):
        result = subprocess.run([
            sys.executable, "-I", str(self.cli), "project", "--field",
            str(field if field is not None else self.field), *map(str, args),
        ], cwd=cwd or self.root, input=body, text=True, capture_output=True)
        if not check:
            return result
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout) if as_json else result.stdout

    def meet(self, *args, cursor=None, **kwargs):
        return self.command("encounter", "--cursor-file",
                            cursor if cursor is not None else self.cursor, *args, **kwargs)

    def enter(self, *, prepare=False, **kwargs):
        page = self.meet(*(["--prepare-write"] if prepare else []), **kwargs)
        while page["kind"] != "locality":
            candidate, = page["candidates"]
            page = self.meet(candidate["id"], **kwargs)
        return page

    @staticmethod
    def files(field):
        return {p.relative_to(field): p.read_bytes() for p in field.rglob("*") if p.is_file()}

    def create_note(self, text, *, repo=None, **kwargs):
        local = self.enter(prepare=True, **kwargs)
        target = next(cell for cell in local["cells"] if cell["at_focus"])
        result = self.meet("--new", target["id"], "--id", "note.v1",
                           "--repo", repo or self.repo, "--cite", "README.md#L1-L2",
                           body=text, **kwargs)
        self.assertEqual(result["cell"], local["entry"])

    def test_bad_git_windows_fail_before_creating_a_field(self):
        evidence = self.repo / "nested directory" / "条件#L2.md"
        evidence.write_text("first line\n第二行\n", encoding="utf-8")
        self.git(self.repo, "add", "--", str(evidence.relative_to(self.repo)))
        self.git(self.repo, "commit", "-qm", "source path containing the window delimiter")
        citation = "nested directory/条件#L2.md#L2"
        opened = self.command("source", "--repo", self.repo, "--at", citation, as_json=False)
        self.assertTrue(opened.endswith(f":{citation}\n2\t第二行\n"))
        for citation in ("README.md#L0-L1", "README.md#L2-L1", "README.md#L1-L99",
                         "missing.md#L1", "README.md", "#L1", "nested directory#L1",
                         "README.md#L1-L", "README.md#L+1"):
            with self.subTest(citation=citation):
                result = self.command("save", "bad.v1", "--at", 0, 0,
                                      "--repo", self.repo, "--cite", "README.md#L1",
                                      "--cite", citation, body="An invalid citation.", check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.field.exists())

    def test_invalid_revision_preserves_cursor_and_valid_fixed_history(self):
        old_commit = self.git(self.repo, "rev-parse", "HEAD")
        self.create_note("Original interpretation.")
        self.enter()
        before = self.files(self.field)
        old_cursor = self.cursor.read_bytes()
        invalid = self.meet("--revise", "note.v1", "--id", "note.v2",
                            "--repo", self.repo, "--cite", "README.md#L1-L99",
                            body="An invalid revision.", check=False)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("line window outside source", invalid.stderr)
        self.assertEqual(self.files(self.field), before)
        self.assertEqual(self.cursor.read_bytes(), old_cursor)

        new_commit = self.commit_source(self.repo, "Revised evidence.\nCondition A.\n")
        revised = self.meet("--revise", "note.v1", "--id", "note.v2",
                            "--repo", self.repo, "--cite", "README.md#L1-L2",
                            body="Revised interpretation.")
        self.assertEqual(revised["effect"], "revision")
        self.assertFalse(self.cursor.exists())
        old = self.command("show", "note.v1")
        current = self.command("show", "note.v2")
        self.assertFalse(old["current"])
        self.assertTrue(current["current"])
        self.assertEqual(old["sources"], [f"{old_commit}:README.md#L1-L2"])
        self.assertEqual(current["sources"], [f"{new_commit}:README.md#L1-L2"])
        original = self.command("source", "--id", "note.v1", "--repo", self.repo, as_json=False)
        self.assertIn("1\tOriginal evidence.", original)
        self.assertNotIn("Revised evidence.", original)
        local = self.enter(cwd=self.repo / "nested directory")
        self.assertEqual(local["entry"], revised["entry"])
        self.assertEqual(self.meet("--recall", "note.v2")["item"]["text"], "Revised interpretation.")

    def test_interrupted_upper_revision_requires_explicit_recovery(self):
        primary = f"{self.git(self.repo, 'rev-parse', 'HEAD')}:README.md#L1"
        policy = EXPERIMENTAL_MULTILAYER_WRITE_POLICY_ID
        for index in (0, 1):
            save_statement(self.field, f"upper.{index}", f"Stored upper {index}", [primary],
                           (index * 2, 0), None, layer=-1, write_policy_id=policy)
        settings = {"surface_layers": [-1], "layers": [-1, 0], "page_size": 1, "order": 0}
        (self.field / "access/encounter.json").write_text(json.dumps(settings), encoding="utf-8")
        first = self.meet()
        self.assertTrue(first["has_more"])
        page_cursor = self.cursor.read_bytes()
        second = self.meet("next")
        candidate, = second["candidates"]
        old_body, = candidate["previews"]
        locality = self.meet(candidate["id"])
        old_id = next(item["id"] for item in locality["items"] if item["text"] == old_body)
        local_cursor = self.cursor.read_bytes()

        original_replace = FileHandleStore.replace_handles

        def stop_after_binding(*args, **kwargs):
            original_replace(*args, **kwargs)
            raise SystemExit("interrupted after binding write")

        with patch.object(FileHandleStore, "replace_handles", stop_after_binding):
            with self.assertRaisesRegex(SystemExit, "after binding write"):
                save_statement(self.field, "interrupted", "Temporary upper", [primary],
                               None, old_id, write_policy_id=policy)
        pending = self.field / "access/reorganization.pending.json"
        self.assertTrue(pending.is_file())
        handles = FileHandleStore(self.field)
        self.assertEqual(handles.binding_for_handle(handles.get("interrupted")).current_statement_id, "interrupted")
        self.assertIn("1\tOriginal evidence.", self.command("source", "--id", "interrupted",
                                                            "--repo", self.repo, as_json=False))
        self.assertTrue(pending.is_file())

        pending_bytes = pending.read_bytes()
        field_before = self.files(self.field)
        for operation in (("show", "interrupted"), ("encounter", "--restart"), ("encounter", "next"),
                          ("encounter", "--recall", old_id), ("encounter", "--defer"), ("find", "Temporary upper"),
                          ("walk",), ("links",), ("storage", "--enable-paged")):
            with self.subTest(operation=operation):
                cursor = local_cursor if "--recall" in operation or "--defer" in operation else page_cursor
                self.cursor.write_bytes(cursor)
                args = (*operation, "--cursor-file", self.cursor) if operation[0] == "encounter" else operation
                rejected = self.command(*args, check=False)
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn("current view unavailable", rejected.stderr)
                self.assertEqual(self.cursor.read_bytes(), cursor)
                self.assertEqual(self.files(self.field), field_before)

        pending.write_bytes(b"incomplete journal")
        self.assertNotEqual(self.command("recover", check=False).returncode, 0)
        self.assertEqual(pending.read_bytes(), b"incomplete journal")
        pending.write_bytes(pending_bytes)
        self.assertEqual(self.command("recover")["status"], "recovered")
        self.assertFalse(pending.exists())
        self.assertEqual(self.command("recover")["status"], "settled")
        self.cursor.write_bytes(page_cursor)
        self.assertEqual(self.meet("next")["candidates"][0]["previews"], [old_body])
        self.cursor.write_bytes(local_cursor)
        self.assertEqual(self.meet("--recall", old_id)["item"]["text"], old_body)
        self.assertTrue(self.command("show", old_id)["current"])
        captured = self.command("show", "interrupted")
        self.assertFalse(captured["current"])
        self.assertEqual(captured["text"], "Temporary upper")

    def test_two_projects_keep_their_cursors_when_ids_and_cells_match(self):
        repo_b = self.make_source("project B", "Other evidence.\nCondition B.\n")
        field_b, cursor_b = repo_b / "sujiben/field", self.root / "session-b.json"
        self.create_note("Project A interpretation.", cwd=self.repo / "nested directory")
        self.create_note("Project B interpretation.", repo=repo_b, field=field_b,
                         cursor=cursor_b, cwd=repo_b / "nested directory")
        self.enter()
        self.enter(field=field_b, cursor=cursor_b)
        before_a, before_b = self.files(self.field), self.files(field_b)
        cursor_a_bytes, cursor_b_bytes = self.cursor.read_bytes(), cursor_b.read_bytes()

        # The same local note ID and cell are valid in both projects. A cursor
        # from A still must not recall B or finish and remove A's navigation.
        for action in (("--recall", "note.v1"), ("--none",), ("--defer",)):
            with self.subTest(action=action):
                invalid = self.meet(*action, field=field_b, cwd=repo_b, check=False)
                self.assertNotEqual(invalid.returncode, 0)
                self.assertIn("cursor belongs to another field", invalid.stderr)
                self.assertEqual(self.cursor.read_bytes(), cursor_a_bytes)
                self.assertEqual(cursor_b.read_bytes(), cursor_b_bytes)
                self.assertEqual(self.files(self.field), before_a)
                self.assertEqual(self.files(field_b), before_b)

        # A changed cwd is harmless when the explicit field and cursor agree.
        self.assertEqual(self.meet("--recall", "note.v1", cwd=repo_b)["item"]["text"],
                         "Project A interpretation.")
        self.assertEqual(self.meet("--recall", "note.v1", field=field_b, cursor=cursor_b,
                                   cwd=self.repo)["item"]["text"], "Project B interpretation.")
        self.assertFalse(self.cursor.exists())
        self.assertFalse(cursor_b.exists())
        source_b = self.command("source", "--id", "note.v1", "--repo", repo_b,
                                field=field_b, as_json=False)
        self.assertIn("1\tOther evidence.", source_b)
        self.assertNotIn("Original evidence.", source_b)


if __name__ == "__main__":
    unittest.main()
