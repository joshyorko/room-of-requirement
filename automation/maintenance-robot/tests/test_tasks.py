from __future__ import annotations

import unittest
from unittest.mock import patch

from maintenance_robot import tasks


class MaintenanceTaskTests(unittest.TestCase):
    def test_progress_reaches_completion_only_after_the_report_is_written(self) -> None:
        with (
            patch.object(tasks, "_load_allowlists", return_value={}),
            patch.object(tasks, "_validate_curated_brewfiles", return_value=[]),
            patch.object(tasks, "update_devcontainer_lockfile"),
            patch.object(tasks, "_write_report") as write_report,
            patch("robocorp.log.info") as emit,
        ):
            tasks.maintenance()
            self.assertEqual(3, emit.call_count)
            self.assertIn("100%", emit.call_args.args[0])

            emit.reset_mock()
            write_report.side_effect = OSError("report failed")
            with self.assertRaises(OSError):
                tasks.maintenance()
            self.assertFalse(any("100%" in call.args[0] for call in emit.call_args_list))

    def test_validates_the_canonical_brewfile_directory(self) -> None:
        canonical = tasks.REPO_ROOT / "src" / "common" / "brew"
        with patch.object(tasks, "BrewfileValidator") as validator_type:
            validator_type.return_value.validate_directory.return_value = []
            self.assertEqual([], tasks._validate_curated_brewfiles())

        validator_type.return_value.validate_directory.assert_called_once_with(canonical)

    def test_unit_tests_runs_unittest_within_the_robot_root(self) -> None:
        with patch.object(tasks.subprocess, "run") as run:
            tasks.unit_tests()

        self.assertEqual(
            [
                tasks.sys.executable,
                "-B",
                "-m",
                "unittest",
                "discover",
                "-s",
                "tests",
                "-v",
            ],
            run.call_args.args[0],
        )
        self.assertEqual(str(tasks.ROBOT_ROOT), run.call_args.kwargs["cwd"])
        self.assertTrue(run.call_args.kwargs["check"])


if __name__ == "__main__":
    unittest.main()
