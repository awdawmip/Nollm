"""Run the project-notebook technical validation slice with stdlib unittest.

Run from any directory using Python 3.11+ and Git. The selected tests install
temporary runtimes and create temporary project fields; they do not change an
active notebook or a user's installed skills. This verifies the CLI workflow,
source/history behavior and project separation, not an LLM or harness session.
"""
from pathlib import Path
import sys
import unittest


REPO = Path(__file__).resolve().parents[3]
sys.path[:0] = [
    str(REPO / "packages/nollm-core/src"),
    str(REPO / "packages/nollm-access/src"),
    str(REPO / "lab/nollm-lab/repository_memory"),
    str(REPO / "lab/nollm-lab"),
]

TESTS = (
    "test_skill_install.InstalledSkillTest.test_native_encounter_is_independent_of_auxiliary_retrieval",
    "test_skill_install.InstalledSkillTest.test_host_scopes_and_existing_skill",
    "test_project_memory",
    "test_project_encounter",
    "test_stored_surface_encounter",
    "test_encounter_page_history",
    "test_project_notebook",
    "test_companion_cli",
)


def main():
    suite = unittest.defaultTestLoader.loadTestsFromNames(TESTS)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
