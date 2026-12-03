# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "check_examples", Path(__file__).resolve().parents[1] / "check_examples.py"
)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

SAMPLE = "examples/rigid_body/pendulum"
ENTRY = f"{SAMPLE}/example_pendulum.py"
RULE = f"/{SAMPLE}/ @maintainer"


class ExampleValidationTests(unittest.TestCase):
    def test_valid_layout_with_support_files_and_shared_modules(self):
        files = [
            "examples/__init__.py",
            "examples/__main__.py",
            "examples/rigid_body/__init__.py",
            ENTRY,
            f"{SAMPLE}/README.md",
            f"{SAMPLE}/tests/test_pendulum.py",
            f"{SAMPLE}/images/preview.jpg",
        ]
        self.assertEqual(checker.validate_examples(files, RULE), [])

    def test_misplaced_files(self):
        for path in ("examples/example_pendulum.py", "examples/rigid_body/example_pendulum.py"):
            with self.subTest(path=path):
                errors = checker.validate_examples([path], RULE)
                self.assertTrue(any(path in error and "misplaced" in error for error in errors))

    def test_nested_example_is_rejected_even_with_valid_entry_point(self):
        errors = checker.validate_examples([ENTRY, f"{SAMPLE}/extra/example_other.py"], RULE)
        self.assertTrue(any("extra directory levels" in error for error in errors))

    def test_folder_without_entry_point(self):
        errors = checker.validate_examples([f"{SAMPLE}/README.md"], RULE)
        self.assertTrue(any("missing a direct example_*.py" in error for error in errors))

    def test_requires_exact_owned_folder_rule(self):
        for rule in (
            "",
            f"# {RULE}",
            "/examples/ @maintainer",
            "/examples/rigid_body/*/ @maintainer",
            f"{SAMPLE}/ @maintainer",
            f"/{SAMPLE} @maintainer",
            f"/{SAMPLE}/",
            f"{RULE}\n/{SAMPLE}/ # clear owners",
            f"/{SAMPLE}/example_pendulum.py @maintainer",
        ):
            with self.subTest(rule=rule):
                errors = checker.validate_examples([ENTRY], rule)
                self.assertTrue(any("missing an explicit owned folder rule" in error for error in errors))

    def test_every_sample_is_checked(self):
        other = "examples/soft_body/cloth"
        errors = checker.validate_examples([ENTRY, f"{other}/example_cloth.py"], RULE)
        self.assertEqual(len(errors), 1)
        self.assertIn(other, errors[0])

    def test_teams_multiple_owners_and_comments(self):
        rule = f"/{SAMPLE}/ @org/team @maintainer # sample owners"
        self.assertEqual(checker.validate_examples([ENTRY], rule), [])


if __name__ == "__main__":
    unittest.main()
