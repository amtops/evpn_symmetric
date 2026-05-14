# README_mp-gb-2-tier-dp_nonconfigured.md — Live Validation Report

End-to-end validation performed on a real NVIDIA AIR simulation deployed from the
`mp-gb-2-tier-dp` CI job with the `--nonconfigured` argument.

| Field | Value |
| --- | --- |
| Simulation endpoint | `ngc-worker110.air-inside.nvidia.com:18358` |
| Deploy date | 2026-05-14 |
| Image actually pulled | `gitlab-master.nvidia.com:5005/cloud-orchestration/spectrum-x-rcp:V2.1.0_GA1` (initial), then **re-verified on `V2.1.0-GA2`** |
| Container name used | `spectrum-x-rcp` |
| Topology deployed by AIR | 1 × `oob-mgmt-server`, 16 leafs, 12 spines, 4 GB hosts |
| Variant config / inventory | `docs/simulations/configs/mp-gb-2-tier-dp_nonconfigured/{config.yaml, hosts}` |

> **Resolution status (2026-05-14, GA2 sweep):** All defects below have been
> addressed in the README **except #7** (timing wording was intentionally left
> as-is per project owner). On re-validation against `V2.1.0-GA2`, the show
> outputs and `validation ping` behaviour are unchanged from GA1 for this
> variant — except that GA2's `validation ping` now natively supports
> dual-plane and returns `failed=0` on this exact topology (which was the
> ground truth used to fix Defect #6).

## Executive summary

The non-configured variant **deploys and configures successfully end-to-end**
with the canonical `config.yaml` + `hosts` files that already live in this
repo. After running `rcp-tool switch configure`, `rcp-tool host configure`,
and `rcp-tool validation ping` the simulation reached full east-west
connectivity with **zero failures, zero unreachable nodes, and zero
config drift** (`validation switch-config` and `validation host-config`
both clean).

The flow described by the README is functionally correct, but the README has
**a number of literal mismatches** that would block a user who is following
copy-paste, and a handful of stale example outputs that would mislead a user
trying to debug. Concrete defects are listed at the bottom.

## Section-by-section comparison

| README section | Live result | Status |
| --- | --- | --- |
| Demo Topology Overview (text/diagram/table) | Live `getent hosts` shows 16 leafs (`leaf-pX-suYY-rZ`) + 12 spines (`spine-pX-s00..s05`) + 4 GB hosts (`gb-suYY-r00-h0Z`) — matches the repo's diagram/table after the recent fixes. | PASS |
| Demo Device Access — `ssh cumulus@leaf-…` from `oob-mgmt-server` "does not require password authentication" | `Permission denied (publickey,password)` — the oob-mgmt-server has **no preinstalled SSH trust** to switches or hosts. Cumulus password (`Cumu1usLinux!`) or `ubuntu`'s `nvidia` must be typed. | **README INCORRECT** (see Defect #1) |
| RCP Installation — install docker | Docker 29.1.3 already installed (README example shows 28.2.2; not a defect, just drift). | PASS w/ drift |
| RCP Installation — `docker login gitlab-master.nvidia.com:5005` | Login succeeded with provided `read_registry` PAT. | PASS |
| RCP Installation — `docker pull cloud-orchestration/spectrum-x-rcp:V2.1.0-GA.1` | **Image `:V2.1.0-GA.1` does not exist** in the `cloud-orchestration/spectrum-x-rcp` repo. Only similar tags are `V2.1.0-GA`, `V2.1.0_GA1`, `V2.1.0-GA2`. Closest literal match `V2.1.0_GA1` was used. | **README INCORRECT** (see Defect #2) |
| RCP Installation — image size = 1.46 GB | Image pulled is 741 MB. | drift only |
| RCP Installation — `docker run … --name spectrum-x-rcp-2.1.0` | The README's own `docker exec` lines throughout the rest of the file use `spectrum-x-rcp` (no version suffix), which **doesn't match** the `docker run --name`. The CI also names it `spectrum-x-rcp`. | **README SELF-INCONSISTENT** (see Defect #3) |
| RCP Configuration — `config.yaml` | Container ships a default `config.yaml` that is `topology: 3-tier, system_type: h100, nic_type: BlueField-3, planes_num: 1` — wrong for every CI demo variant. The README correctly instructs to overwrite with the repo's canonical file, and once overwritten everything works. | PASS |
| RCP Configuration — `inventory/hosts` | Canonical `hosts` file from `docs/simulations/configs/mp-gb-2-tier-dp_nonconfigured/hosts` installs and is read correctly (`rcp-tool` sees 16 leafs + 12 spines + 4 active GB hosts; 104 hosts in `[disabled]`). | PASS |
| `rcp-tool switch show --brief` | Live output produces **28 rows** (16 leafs + 12 spines). README's embedded example only shows **24 rows** (16 leafs + 8 spines). | **README INCORRECT** (see Defect #4) |
| `rcp-tool switch show --brief` ASN allocation | Live: leaf ASN restarts per plane (`leaf-p1-su00-r0 = 4200000000`). README: leaf ASN continues across planes (`leaf-p1-su00-r0 = 4200000008`). | **README INCORRECT** (see Defect #5) |
| `rcp-tool switch show --ports` | 440 lines of switch port output. Spot checks match the README's first ~10 sample rows exactly (host-to-leaf IPs `172.16.0.1`, leaf-to-spine `10.254.0.x`). | PASS |
| `rcp-tool host show --ports` | 36 lines. Every shown row in the README's sample table matches the live output exactly. | PASS |
| `rcp-tool host configure --generate` | Produces `gb-su00-r00-h00.yaml`, `gb-su00-r00-h01.yaml`, `gb-su01-r00-h00.yaml`, `gb-su01-r00-h01.yaml` — naming matches the **fixed** README (was previously `rack00`, which would have been wrong). | PASS |
| `rcp-tool switch configure` | All 16 leafs + 12 spines configured, `ok=12 changed=6 failed=0` per leaf, `ok=10 changed=6 failed=0` per spine, completed in **1m 43s** (README estimates ~10 min — significantly faster). | PASS |
| `rcp-tool host configure` | All 4 active hosts: `ok=16 changed=12 failed=0`, completed in **15 s** (README estimates ~5 min). | PASS |
| `rcp-tool validation ping` ("ping all other nodes") | Every NIC on `gb-su00-r00-h00` successfully pings every IP on every peer host across both planes and all 4 rails. PLAY RECAP: `ok=2 failed=0 unreachable=0`. The README's example output (lines 957–1000) shows **multiple ping failures with retries**, captured from a broken state. | **README MISLEADING** (see Defect #6) |
| `rcp-tool validation switch-config` | All 28 switches: `ok=8 changed=0 failed=0` — zero config drift detected. | PASS (not shown in README) |
| `rcp-tool validation host-config` | All 4 hosts: `ok=18 failed=0` — host validator passes. | PASS (not shown in README) |

## README defects requiring a fix

Status legend: ✅ resolved on V2.1.0-GA2 sweep · ⏭ deferred per owner.

1. **[✅] Defect #1 — passwordless cumulus SSH claim (line 98).**
   *"Accessing `cumulus` nodes from the `oob-mgmt-server` does not require
   password authentication."* Not true on the V2.1.0_GA1 AIR image (and likely
   on this whole AIR generation). The user has to type `Cumu1usLinux!` for
   `cumulus@…` and `nvidia` for `ubuntu@…` if they're connecting interactively.
   RCP itself works because it uses `ansible_ssh_pass` from `inventory/hosts`.

2. **[✅] Defect #2 — image tag does not exist (line 178).**
   `gitlab-master.nvidia.com:5005/cloud-orchestration/spectrum-x-rcp:V2.1.0-GA.1`
   returns *"not found"*. Available V2.1 GA tags in that registry are
   `V2.1.0-GA`, `V2.1.0_GA1`, `V2.1.0-GA2`. The README should reference one of
   the real tags (e.g. `V2.1.0_GA1` or the latest `V2.1.0-GA2`) and that same
   tag must appear consistently in every subsequent `docker exec` example.

3. **[✅] Defect #3 — container name is self-inconsistent.**
   The `docker run` example uses `--name spectrum-x-rcp-2.1.0`, but every
   later `docker exec` example in the file uses `spectrum-x-rcp`. Pick one and
   apply it throughout. (Recommend `spectrum-x-rcp` to match `ci/air/run_simulation.py`.)

4. **[✅] Defect #4 — `switch show --brief` table understates spines (lines 760–788).**
   Example shows 4 spines per plane (`spine-pX-s00..s03`) → 8 total. Real
   output for this CI variant has 6 spines per plane → **12 total**. The
   missing rows are `spine-p0-s04`, `spine-p0-s05`, `spine-p1-s04`,
   `spine-p1-s05`. (Same defect as the topology-overview table I already
   fixed in the previous round.)

5. **[✅] Defect #5 — leaf ASN allocation in the same `switch show --brief` table.**
   README shows ASN continuing across the plane boundary
   (`leaf-p1-su00-r0 = 4200000008`). The actual `V2.1.0_GA1` RCP restarts the
   ASN counter at each plane (`leaf-p1-su00-r0 = 4200000000`). Either the
   README pre-dates a code change or the RCP behaviour drifted; the README
   should be regenerated against the current code path.

6. **[✅] Defect #6 — `validation ping` example shows a broken sim (lines 957–1000).**
   The block shows multiple `RETRYING` and `failed: …` ansible items. On a
   correctly-configured non-configured demo `validation ping` returns zero
   failures. The README should show a *successful* ping run as the canonical
   example, and only optionally include a failure example in a separate
   "troubleshooting" subsection.

7. **[⏭] Minor — timing claims.** README says switch configure takes ~10 min and
   host configure ~5 min. Actual were 1m 43s and 15s respectively (AIR
   simulation is much faster than a real fabric). Not a correctness defect;
   easy to soften the wording to *"can take several minutes"*. **Owner decision:
   leave as-is.**

8. **[✅] Minor — Docker version output drift (line 122).** README sample shows
   `Docker version 28.2.2`. The current AIR oob image runs `Docker 29.1.3`.
   Replaced with a `<version>` / `<build>` placeholder so the example doesn't
   need to be touched on every Docker upgrade.

## Final state on the live simulation

- Container `spectrum-x-rcp` is up.
- `~/spectrum-x-rcp/config/config.yaml` and `~/spectrum-x-rcp/inventory/hosts`
  are populated with the canonical non-configured values.
- 28 generated switch YAMLs in `switch/out/` and 4 host YAMLs in `host/out/`.
- `docker logout` was performed at the end — the GitLab PAT is no longer
  cached in `/root/.docker/config.json`.

## How this validation was driven

- SSH session to oob-mgmt-server via `paramiko` (password auth) with
  `/tmp/oob.py` / `/tmp/oob_login.py` / `/tmp/oob_scp.py` helpers.
- Canonical files SCP'd from `docs/simulations/configs/mp-gb-2-tier-dp_nonconfigured/`
  on the developer workstation directly into `~/spectrum-x-rcp/{config,inventory}/`
  on the AIR-deployed oob-mgmt-server.
- All RCP commands ran inside the container via `sudo docker exec spectrum-x-rcp`.
- Full RCP output logs live on the oob-mgmt-server at `/tmp/{switch_configure,
  host_configure, validation_ping, val_swcfg, val_hcfg}.log` and can be
  retrieved with the same SCP helper.
