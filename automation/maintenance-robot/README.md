# Maintenance Robot

Automated upkeep for the Room of Requirement repository leveraging `rcc` and Robocorp tasks.

## Overview

This robot keeps the repository fresh by automating version updates for:

1. **Specialized download pins** - Updates allowlisted package pins and paired digests
2. **Feature locks** - Refreshes every supported feature-enabled devcontainer config
3. **Curated Brewfile validation** - Catches renamed formulas or missing taps before image builds or on-demand installs break

Renovate owns standard GitHub Actions, Dockerfile, and pre-commit dependency updates. The retained
`update-workflows`, `update-downloads`, and `update-homebrew` tasks are manual compatibility tools.

### What This Robot Does NOT Update

**Homebrew packages are NOT auto-updated.** With our Homebrew-first architecture:
- Shell essentials are baked into the image; `bbrew` installs on demand via `ujust bbrew`
- Docker Compose is baked from the pinned upstream Docker Compose release, not from the
  Docker-in-Docker feature's moving `v2` shortcut
- On-demand tools are installed via curated Brewfiles in `src/common/brew/`
- Homebrew handles versioning naturally via `brew update && brew upgrade`
- The `homebrew.json` allowlist is informational only - it logs versions but doesn't modify files

## Repository Layout

```
automation/maintenance-robot/
├── allowlists/
│   ├── downloads.json          # external download pins (with regex patterns)
│   ├── github_actions.json     # allowlisted GitHub Actions + version constraints
│   └── homebrew.json           # core Homebrew tools (informational/logging only)
├── conda.yaml                  # RCC provider plan for Python, Node.js and PyPI packages
├── robot.yaml                  # robot definition consumed by rcc
├── src/maintenance_robot/
│   ├── __init__.py
│   ├── allowlist_loader.py
│   ├── devcontainer_lock.py
│   ├── downloads.py
│   ├── github_actions.py
│   ├── github_api.py
│   ├── homebrew.py
│   ├── npm_api.py
│   ├── pypi_api.py
│   ├── reporter.py
│   └── tasks.py
└── README.md
```

Generated artefacts (for example `output/maintenance_report.json`) are ignored via `.gitignore`.

## Running Locally

Use RCC 18.20.1 or newer for the pinned uv provider. CI uses 18.20.2.
Rattler installs Python and Node.js from conda-forge. RCC uses uv to install
the PyPI packages listed under `pip:`. Robocorp Tasks checks the runtime pip
version before enabling native certificate stores. The bot uses
`actions-robot-utils` to send progress to Robocorp Log.

From the repository root, resolve the environment and run the non-mutating tests.

```shell
rcc ht vars -r automation/maintenance-robot/robot.yaml --json
rcc run -r automation/maintenance-robot/robot.yaml -t unit-tests --silent
```

Run maintenance to update tracked files.

```shell
rcc run -r automation/maintenance-robot/robot.yaml --task maintenance --silent
```

### Refreshing a stale environment

RCC selects the matching platform freeze in `output/` before `conda.yaml`.
Freezes include post-install commands. If RCC tries to run a removed script
or ignores changed pins, move just the selected freeze aside and run the tests
to generate a new one. On Linux x86-64, run these commands from the repository root.

```shell
robot=automation/maintenance-robot
freeze="$robot/output/environment_linux_amd64_freeze.yaml"
mv "$freeze" "$freeze.$(date +%s).bak" &&
  rcc run -r "$robot/robot.yaml" -t unit-tests --silent
```

### Available Tasks

| Task | Command | Description |
|------|---------|-------------|
| **maintenance** | `--task maintenance` | Full maintenance run (recommended) |
| **update-workflows** | `--task update-workflows` | Update GitHub Actions only |
| **update-downloads** | `--task update-downloads` | Update external download pins only |
| **update-lockfile** | `--task update-lockfile` | Regenerate devcontainer-lock.json only |
| **update-homebrew** | `--task update-homebrew` | Log Homebrew versions (informational only) |
| **validate-brewfiles** | `--task validate-brewfiles` | Validate curated Brewfiles resolve through Homebrew |
| **test-devcontainer** | `--task test-devcontainer` | Test devcontainer build |
| **unit-tests** | `--task unit-tests` | Run non-mutating maintenance-robot unit tests |

A summary of changes is written to `automation/maintenance-robot/output/maintenance_report.json`.

## Allowlist Strategy

### downloads.json

Targets files for version and digest updates:
- **PyPI packages**: Fetch latest version for Python dependencies
- **GitHub releases**: Track the RCC `uv-version` pin from `astral-sh/uv` releases
- **Docker Hub images**: Fetch latest matching tag and refresh pinned digests
- Uses regex patterns with named groups: `(?P<version>...)`

Example entry:
```json
{
  "requests": {
    "source": "pypi",
    "package": "requests",
    "max_major": null,
    "include_prerelease": false,
    "targets": [{
      "file": "automation/maintenance-robot/conda.yaml",
      "patterns": ["requests==(?P<version>[0-9]+\\.[0-9]+\\.[0-9]+)"]
    }]
  }
}
```

### github_actions.json

Constrains GitHub Actions updates by:
- `max_major`: Maximum major version allowed (prevents breaking changes)
- `source`: `release` or `tag`
- `include_prerelease`: Whether to include pre-release versions

### homebrew.json

**Manual informational only** - tracks versions of core tools we rely on across the image and on-demand Brewfile flow.
No file updates are performed. This is useful for:
- Monitoring what versions are available
- Reporting in maintenance logs
- Knowing when to rebuild the image for security patches

### Curated Brewfile validation

The robot now validates `src/common/brew/*.Brewfile` entries with Homebrew itself before
declaring a maintenance run healthy. This is intentionally validation-only:
- It does not rewrite Brewfiles
- It does not auto-upgrade formulas
- It does catch renamed formulas, missing taps, and other resolution errors that would otherwise
  surface later during image builds or on-demand installs

CI installs Homebrew before running the robot and sets `REQUIRE_BREWFILE_VALIDATION=1`, so missing
`brew` is a hard failure there. Local runs without Homebrew still skip this validation unless that
environment variable is set.

## CI Integration

The GitHub Actions workflow `.github/workflows/rcc-maintenance.yml` runs the non-mutating unit suite before its daily specialized maintenance task. When changes are detected, they are committed on a maintenance branch for review.
