---
name: t3os-space-allocation
description: Use when a change touches T3OS space allocation, destroy order, display numbers, VNC ports, or Chrome profile directories in src/ubuntu-t3os/vendor/t3os/root/usr/local/bin/t3os-space.
---

# T3OS space allocation

A space number `n` owns display `:{100+n}`, VNC port `5910+n`, and Chrome profile `~/.cache/t3os/spaces/<n>/chrome`. Two live sessions must never receive the same `n`. A number must stay unavailable until its X server has stopped.

## Does this change touch the verified code?

Read the diff. Recheck when it edits any of:

- `src/ubuntu-t3os/vendor/t3os/root/usr/local/bin/t3os-space` functions `display`, `port`, `taken`, `Spaces.create`, `Spaces.start`, `Spaces.destroy`
- `tests/ubuntu-t3os-browser-smoke.py` isolation checks

Unrelated image, scan, or docs changes do not need this check.

## Run

```bash
bash verification/t3os-space-allocation/run.sh
```

The script checks that `destroy()` stops the slice and removes the X socket before it returns `n` to `free`, then model-checks `Spaces.tla` with TLC. Read every TLC result with the pstack `/statechart` skill. Do not treat a raw TLC log as the hand-off.

Pinned tools: Java 21, TLC from `tla2tools.jar` installed by that statechart run, model bounds `SpaceIds = {1, 2, 3}` and `Broken = FALSE`.

## Real bug or model error

- `check-order.py` fails: the real `destroy()` order changed. That is a code bug unless the change intentionally moved the free step and the model was updated in the same commit.
- TLC breaks `NoFreeWhileXUp`: a number became free while its X server was still modeled as running. Map the counterexample to `create()` / `destroy()` before changing the invariant.
- TLC breaks and the code still stops X before freeing `n`: the model drifted. Fix the model, do not weaken `NoFreeWhileXUp`.
- The model passes and the browser smoke shows two sessions on one display: the model missed a step. Add that step, then recheck.

## Update the model

Keep each action on the code line named in `Spaces.tla`. If `create()` stops reserving `n` under the lock, or `destroy()` frees `n` earlier, change the action and show `SpacesBroken.cfg` still fails. Move the sync commit below only after the model matches the code at the new commit.

## Coverage

- `src/ubuntu-t3os/vendor/t3os/root/usr/local/bin/t3os-space`: `display`, `port`, `Spaces.create`, `Spaces.start`, `Spaces.destroy`
- Sync commit: recorded after this skill's first passing run on the branch that added it. Until that commit exists, treat the working tree as the sync point and replace this line with the commit that lands the model.

Out of scope: Tailscale forwards, the 30-minute reconnect wait, systemd unit startup order, and Chrome itself.
