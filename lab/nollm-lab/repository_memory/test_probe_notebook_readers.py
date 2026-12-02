"""Check the live probe's blind inputs, native routing and scoring without a provider."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import subprocess

from probe_notebook_readers import fixture, measure, trial


class ReaderProbeTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.case = fixture(self.root, 84621)[1]
        self.cursor = self.root / "cursor"

    def test_no_context_withholds_the_reference_and_answer(self):
        def abstain(prompt):
            self.assertNotIn(self.case["active"], prompt)
            self.assertNotIn(self.case["reference"], prompt)
            return {"answer": None, "source": None}
        result = trial(self.root, self.case, "no_context", self.cursor, abstain)
        self.assertTrue(result["abstained"])
        self.assertFalse(result["exact_answer"])
        self.assertFalse(self.cursor.exists())

    def test_native_choices_precede_source_and_match_direct_source_control(self):
        prompts = []
        def inspect(prompt):
            prompts.append(prompt)
            if len(prompts) < 3:
                self.assertNotIn(self.case["active"], prompt)
                self.assertNotIn(self.case["reference"], prompt)
                options = json.loads(prompt.splitlines()[-1])
                if len(prompts) == 1:
                    self.assertEqual(len(options), 3)
                    return {"id": next(o["id"] for o in options if "intake" in o["previews"][0])}
                self.assertEqual([o["id"] for o in options], [self.case["id"]])
                return {"id": options[0]["id"]}
            self.assertIn(self.case["reference"], prompt)
            self.assertIn(self.case["active"], prompt)
            return {"answer": self.case["active"], "source": self.case["reference"]}

        result = trial(self.root, self.case, "native", self.cursor, inspect)
        self.assertTrue(result["exact_answer"] and result["exact_source"])
        self.assertEqual(result["entry"], [0, *self.case["cell"]])
        trial(self.root, self.case, "source", self.cursor, inspect)
        self.assertEqual(prompts[-1], prompts[-2])

    def test_native_subprocess_failure_is_retained_per_trial(self):
        error = subprocess.CalledProcessError(2, ["memory.py"], stderr="invalid candidate")
        with patch("probe_notebook_readers.cli", side_effect=error):
            result = measure(self.root, self.case, "native", "test-model", "")
        self.assertEqual(result["error"], "native command exited 2: invalid candidate")
        self.assertEqual(result["calls"], [])

    def test_invalid_navigation_and_malformed_abstention_are_failures(self):
        with self.assertRaisesRegex(ValueError, "not observed"):
            trial(self.root, self.case, "native", self.cursor, lambda prompt: {"id": self.case["id"]})
        with self.assertRaisesRegex(ValueError, "missing answer"):
            trial(self.root, self.case, "no_context", self.cursor, lambda prompt: {})


if __name__ == "__main__":
    unittest.main()
