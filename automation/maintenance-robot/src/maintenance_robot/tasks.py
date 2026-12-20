from __future__ import annotations

import json
import logging
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict

from actions.robot_utils import ProgressTracker, RobotLog
from robocorp.tasks import get_current_task, get_output_dir, task

from maintenance_robot.allowlist_loader import load_allowlist
from maintenance_robot.brewfiles import BrewfileValidator
from maintenance_robot.downloads import DownloadsUpdater
from maintenance_robot.github_actions import GitHubActionsUpdater
from maintenance_robot.homebrew import HomebrewUpdater
from maintenance_robot.reporter import MaintenanceReport
from maintenance_robot.devcontainer_lock import update_devcontainer_lockfile

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

PACKAGE_DIR = Path(__file__).resolve().parent
ROBOT_ROOT = Path(os.getenv("ROBOT_ROOT", str(PACKAGE_DIR.parent.parent))).resolve()
REPO_ROOT = ROBOT_ROOT.parent.parent


@task
def maintenance() -> None:
    """Run specialized maintenance that is not owned by Renovate.

    This robot focuses on:
    Renovate owns standard GitHub Actions, Dockerfile, and pre-commit updates.
    This task updates only allowlisted specialized downloads, validates canonical
    Brewfiles, and refreshes feature lockfiles.
    """

    allowlists = _load_allowlists()
    report = MaintenanceReport()
    failures: list[str] = []
    progress = ProgressTracker("Maintenance", 3, emit=RobotLog().info)

    # Update specialized allowlisted downloads. Standard Dockerfile dependencies
    # remain Renovate-owned and are marked manual-only in the allowlist.
    downloads_allowlist = allowlists.get("downloads", {})
    if downloads_allowlist:
        downloads_updater = DownloadsUpdater(downloads_allowlist, repo_root=REPO_ROOT, report=report)
        downloads_updater.update_targets()
    progress.update(1, f"Download changes: {len(report.downloads)}")

    brewfile_issues = _validate_curated_brewfiles()
    if brewfile_issues:
        failures.append(
            "Curated Brewfile validation failed: "
            + "; ".join(
                f"{issue.brewfile.name} -> {issue.entry_type} {issue.name}: {issue.detail}"
                for issue in brewfile_issues
            )
        )

    progress.update(2, f"Brewfile issues: {len(brewfile_issues)}")

    # Regenerate devcontainer lockfile to keep feature digests pinned
    update_devcontainer_lockfile(REPO_ROOT, report)

    _write_report(report)
    if failures:
        raise RuntimeError("\n".join(failures))
    progress.update(3, f"Feature lock changes: {len(report.lockfile)}")


@task
def update_workflows_only() -> None:
    """Update GitHub Actions workflows only."""
    allowlists = _load_allowlists()
    report = MaintenanceReport()
    workflows_dir = REPO_ROOT / ".github" / "workflows"
    updater = GitHubActionsUpdater(allowlists.get("github_actions", {}), report=report)
    updater.update_workflows(workflows_dir)
    _write_report(report)


@task
def update_downloads_only() -> None:
    """Update external download pins with version/digest updates."""
    allowlists = _load_allowlists()
    report = MaintenanceReport()
    downloads_updater = DownloadsUpdater(
        allowlists.get("downloads", {}),
        repo_root=REPO_ROOT,
        report=report,
    )
    downloads_updater.update_targets(include_manual=True)
    _write_report(report)


@task
def update_devcontainer_lock_only() -> None:
    """Regenerate the devcontainer lockfile only."""
    report = MaintenanceReport()
    update_devcontainer_lockfile(REPO_ROOT, report)
    _write_report(report)


@task
def test_devcontainer_build() -> None:
    """Test devcontainer build using @devcontainers/cli."""
    logging.info("Testing devcontainer build with @devcontainers/cli...")

    try:
        # Use devcontainer CLI to build
        cmd = [
            "devcontainer", "build",
            "--workspace-folder", str(REPO_ROOT),
            "--log-level", "info",
        ]
        logging.info("Running: %s", " ".join(cmd))
        # Stream output in real-time instead of capturing it
        subprocess.run(
            cmd,
            check=True,
            cwd=str(REPO_ROOT),
        )
        logging.info("Build successful!")
    except subprocess.CalledProcessError as e:
        logging.error("Build failed with exit code %d", e.returncode)
        raise
    except FileNotFoundError:
        logging.error("devcontainer CLI not found. Ensure @devcontainers/cli is installed via npm.")
        raise


@task
def unit_tests() -> None:
    """Run the non-mutating maintenance-robot unit suite in the RCC environment."""
    subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=str(ROBOT_ROOT),
        check=True,
    )


@task
def update_homebrew_only() -> None:
    """Query and log Homebrew formula versions (informational only - no file updates).

    Since we use Homebrew-first with curated Brewfiles, tools are updated via
    `brew update && brew upgrade`, not via this maintenance robot.
    """
    allowlists = _load_allowlists()
    report = MaintenanceReport()
    homebrew_updater = HomebrewUpdater(allowlists.get("homebrew", {}), report=report)
    versions = homebrew_updater.update_formulas()
    if versions:
        logging.info("Homebrew formula versions (baked into image): %s", versions)
    _write_report(report)


@task
def validate_brewfiles_only() -> None:
    """Validate curated Brewfiles without installing their full contents."""
    report = MaintenanceReport()
    issues = _validate_curated_brewfiles()
    _write_report(report)
    if issues:
        raise RuntimeError(
            "Curated Brewfile validation failed:\n"
            + "\n".join(
                f"- {issue.brewfile.name}: {issue.entry_type} {issue.name}: {issue.detail}"
                for issue in issues
            )
        )


def _load_allowlists() -> Dict[str, Dict[str, dict]]:
    allowlists_dir = ROBOT_ROOT / "allowlists"
    return {
        "github_actions": load_allowlist(allowlists_dir / "github_actions.json"),
        "downloads": load_allowlist(allowlists_dir / "downloads.json"),
        "homebrew": load_allowlist(allowlists_dir / "homebrew.json"),
    }


def _validate_curated_brewfiles():
    brew_dir = REPO_ROOT / "src" / "common" / "brew"
    if not brew_dir.exists():
        logging.info("No curated Brewfile directory found at %s", brew_dir)
        return []

    validator = BrewfileValidator()
    issues = validator.validate_directory(brew_dir)
    if not issues:
        logging.info("Curated Brewfile validation passed")
    return issues


def _resolve_output_dir() -> Path:
    output_dir = get_output_dir()
    if output_dir is not None:
        return output_dir.resolve()
    # Fallback keeps behavior when this module is invoked outside task execution.
    return Path(os.getenv("ROBOT_ARTIFACTS", str(ROBOT_ROOT / "output"))).resolve()


def _current_task_name() -> str:
    current_task = get_current_task()
    if current_task is None:
        return "<outside-task>"
    return current_task.name


def _write_report(report: MaintenanceReport) -> None:
    output_dir = _resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "maintenance_report.json"
    report_path.write_text(json.dumps(report.to_dict(), indent=2), encoding="utf-8")
    logging.info("Wrote maintenance report for task '%s' to %s", _current_task_name(), report_path)
