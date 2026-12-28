"""Install a portable repository-memory skill into a new directory."""
import argparse
from itertools import pairwise
import os
from pathlib import Path
from shutil import copy2
import subprocess
from tempfile import TemporaryDirectory


LAB = Path(__file__).resolve().parent
REPO = LAB.parents[2]
SKILL_NAME = "nollm-repository-memory"
HOST_DIRS = {
    "codex": {"user": ".agents", "repo": ".agents"},
    "opencode": {"user": ".agents", "repo": ".agents"},
    "copilot": {"user": ".copilot", "repo": ".github"},
}


def host_destination(host, scope, repo):
    if scope == "repo":
        result = subprocess.run(["git", "-C", str(repo or "."), "rev-parse", "--show-toplevel"],
                                capture_output=True)
        if result.returncode:
            raise ValueError("repository installation requires a Git worktree; use --repo PATH")
        root = Path(os.fsdecode(result.stdout.removesuffix(b"\n").removesuffix(b"\r")))
    else:
        root = Path.home()
    return root / HOST_DIRS[host][scope] / "skills" / SKILL_NAME


def new_destination(destination):
    """Apply the repository license at the final install or deployment path."""
    destination = Path(destination).expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        raise ValueError(f"destination already exists: {destination}; choose a new directory")
    # Resolve both the spelling chosen by the caller and the filesystem target.
    def locations(path):
        for location in (Path(os.path.normpath(path)), path.resolve()):
            yield tuple(map(str.casefold, location.parts))

    custom = os.environ.get("CLAUDE_CONFIG_DIR")
    excluded = tuple(locations(Path(custom).expanduser().absolute() / "skills")) if custom else ()
    for parts in locations(destination):
        if ((".claude", "skills") in pairwise(parts)
                or any(parts[:len(prefix)] == prefix for prefix in excluded)):
            raise ValueError("No Claude Strict License excludes Claude Code skill targets (.claude/skills)")
    return destination


def install(destination):
    destination = new_destination(destination)
    source = LAB / "skills" / SKILL_NAME
    files = {source / "SKILL.md": Path("SKILL.md"),
             source / "scripts/memory.py": Path("scripts/memory.py"),
             REPO / "LICENSE": Path("LICENSE")}
    for path in (source / "references").rglob("*.md"):
        files[path] = path.relative_to(source)
    runtime = Path("scripts/runtime")
    for name in ("field_demo.py", "repo_notes.py", "task_recall.py", "facts.py", "extra_languages.py", "records.py",
                 "router.py", "query-lexicon.tsv", "machine_field.py", "check_marks.py", "language_profiles.json",
                 "aoci_rows.py", "geocode.py", "geometry_cli.py", "native_geo.py", "coverage_cli.py", "project_memory.py",
                 "local_reorganization.py", "source_snapshot.py"):
        files[LAB / name] = runtime / name
    # Install the runtime independently of the Host's persistent working fields.
    files[LAB / "enterprise_math/research.py"] = runtime / "enterprise_math/research.py"
    for name in ("__init__.py", "local_p8_cli.py", "rational_geometry.py", "rational_coverage.py",
                 "rational_affine_kernel.py", "adaptive_rational_kernel.py",
                 "quantized_rational_kernel.py", "local_quantized_rational_kernel.py"):
        files[LAB.parent / "geometry" / name] = runtime / "geometry" / name
    for package in ("nollm-core", "nollm-access"):
        src = REPO / "packages" / package / "src"
        for path in (src / package.replace("-", "_")).rglob("*.py"):
            files[path] = runtime / path.relative_to(src)

    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent, prefix=".nollm-install-") as staging:
        root = Path(staging) / SKILL_NAME
        for path, relative in files.items():
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            copy2(path, target)
        root.rename(destination)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--dest", type=Path, help="new skill directory, including the skill name")
    target.add_argument("--host", choices=HOST_DIRS, help="install into a host's skill directory")
    parser.add_argument("--scope", choices=("user", "repo"), help="installation scope (default: user)")
    parser.add_argument("--repo", type=Path, help="target worktree for --scope repo (default: current directory)")
    args = parser.parse_args()
    if args.dest is not None and (args.scope or args.repo is not None):
        parser.error("--scope and --repo select host locations; use --host with these options")
    if args.repo is not None and args.scope != "repo":
        parser.error("--repo requires --scope repo")
    try:
        destination = args.dest or host_destination(args.host, args.scope or "user", args.repo)
        print(install(destination))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
