---
name: verify-wolfi-systemd
description: Verify RoR Wolfi systemd boot ordering, user services, restart/recreation, and disposable cleanup after changes to the covered runtime or smoke scripts.
---

# Verify Wolfi systemd lifecycle

The property is that user workloads cannot be admitted before successful HOME initialization and the UID 1000 logind/user-manager prerequisites. A false success can expose an unusable persistent home to services.

Read the installed `pstack:statechart` skill before checking this TLA+ model. Copy this directory's model, configuration, and view files into a fresh scratch directory outside the repository, and use that skill's current runner. Read every result through `/statechart`; do not infer real container readiness from a model pass.

Coverage: `src/common/entrypoint.sh` home-seeder result handling and the legacy delegation path; `src/wolfi/systemd/*.service` ordering, lingering and Docker ownership; `src/wolfi/.devcontainer/Dockerfile` final targets; `src/wolfi-systemd/.devcontainer/devcontainer.json` UID/private-cgroup contract; `.github/scripts/wolfi-systemd-runtime-smoke.sh` lifecycle and cleanup; `tests/wolfi-systemd-homebrew-smoke.sh` Redis identity and listener; `.github/scripts/podman-smoke.sh` quota evidence. Check the private namespace in `src/wolfi/.devcontainer/devcontainer.json` and `.github/scripts/runtime-smoke.sh` too. The model abstracts systemd/API commands as atomic outcomes. Package names, CI fixture selection and supply-chain gates require their existing executable regression tests.

Source synchronization baseline: `88677fd1c4c654d2715631b2ea4bd859a6994ae9`. Confirm the mapping against the covered source before moving this baseline to a later commit.

Use `SystemdGood.cfg`, `SystemdSeedRejected.cfg`, `LegacyWolfi.cfg`, `MissingCgroup.cfg`, `DockerUnavailable.cfg`, `VolumeCollision.cfg`, and `KvmAvailable.cfg` as passing scenarios. `MissingPackages.cfg` must violate `StartupSettles`: PID 1 and D-Bus can run while a missing `systemd-logind-service` prevents initialization and user-manager readiness. Hosted run 42629208843/job 129201432555 replayed this path; the Dockerfile now installs that split package and checks its service/binary plus both user-manager template units at build time.

`SystemdSeedIgnored.cfg` reproduces the old warning-and-continue defect and must violate `InitCompleteRequiresSeed`, `ManagerRequiresBootstrap`, and `BrewServiceContract`. `PodmanPrepFailure.cfg` and `KvmPrepFailure.cfg` must violate `RuntimeSmokePasses`. `CgroupHost.cfg` and `UidRemapped.cfg` must reject their configuration invariants. `UidRemapped.cfg` also breaks `StartupSettles` because the manager requires UID 1000. `LegacyQuotaMissing.cfg` must break only `LegacyQuotaPasses`. An unexpected result is a verification failure, not permission to weaken a rule.

Run `bash tests/wolfi-systemd-init-test.sh` to replay the seeder counterexample against actual shell control flow. It redirects only the external seeder in a scratch copy and fakes host-mutating commands. The test must reject failed systemd initialization while preserving legacy warning-and-continue behavior.

Bounds: one container at a time, at most two fresh recreations, one Docker daemon and one tracked Redis MainPID and one owned-listener witness per running generation. Weak fairness applies to startup and smoke-gate actions; explicit container stop cancels startup. HOME and its probe unit persist across recreation; runtime-installed Python and Redis do not. Reinstalling the formula is an explicit disposable-test action, never image startup behavior.

Model checks do not establish actual PID 1, cgroup delegation, PAM/D-Bus behavior, Homebrew service readiness, Devsy SSH/IDE behavior, or KVM availability. Run `.github/scripts/runtime-smoke.sh IMAGE wolfi-systemd` only with an identified disposable candidate/runtime. Record image identity and each unavailable gate as NOT VERIFIED or NOT RUN. Use `/maintain-formal-verification-skill` after covered source changes that were not rechecked.

## Source mapping

Commit `2576420` replaced the T3 scratch HOME and single-process checks with the
installed Redis executable at MainPID and an owned listening socket. The probe
does not count other processes or sockets. `57449c2` installs Python before
formula setup. Both survive a restart and must be installed again on recreation.

Commit `88677fd` requires a positive 1:4 quota-to-period ratio in the nested
container. Both flavors use `CpuQuotaEnforced` for this observation. Legacy
scenarios assume successful storage setup and a private root owned by the
non-root user with CPU available but not enabled for children.
`PodmanPrepSucceeds` represents the bounded dind invocation there and storage
preparation on systemd. The model excludes other entrypoint branches, actual
kernel writes, and helper timing. The legacy quota check isolates the CPU
probe after successful Docker and network setup.

The model's Brew activation abstracts completed application readiness, not just an active systemd unit. Real startup is asynchronous: the smoke must wait up to 30 seconds for a TCP listener owned by the original service PID. `python3 tests/ci-execution-test.py HomebrewListenerTests` executes the actual probe against deterministic procfs/clock fixtures for delayed readiness, absent/foreign listeners and process exit. These fixtures cannot prove the real application's readiness; only disposable runtime execution can.

Podman cgroup-manager selection is outside the model's storage/readiness abstraction. `python3 tests/ci-execution-test.py PodmanManagerTests` requires `cgroupfs` for original Wolfi and `systemd` for the opt-in flavor, rejecting the opposite manager for each. Real smoke prints the complete rootless/storage/network/manager tuple and still runs networking, CPU-limit and bind-mount checks. A modeled Podman pass cannot substitute for these runtime checks.


## Reproduce

From the scratch copy, set `STATECHART` to the installed skill's
`scripts/statechart` executable. Use a new output directory for each run.

```sh
for cfg in *.cfg; do
    "$STATECHART" WolfiSystemdLifecycle.tla --config "$cfg" \
        --view WolfiSystemdLifecycle.view.ts --out "${cfg%.cfg}"
done
```

Compare each `report.md` against the expected violations above, including
temporal properties. Exit 1 alone cannot distinguish expected failures.
Reject missing reports, skipped rules, and any extra or missing violation.
The view omits self-transitions and unlabeled lifecycle steps such as
`AutoStartPersistedBrew`. Use TLC traces for unprojected state.
