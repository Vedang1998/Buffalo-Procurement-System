# Buffalo Procurement OS — Codex Handoff

**Updated:** 2026-12-18 (UTC)

**Phase numbering:** This handoff follows `procurement/docs/authority/03_REPLIT_BUILD_EXECUTION_PROMPT_v2_1.md`: Phase 3 is catalog reconciliation and Phase 4 is historical ShopifyQL sales backfill/reconciliation.

This is an operational checkpoint, not a replacement for the canonical specification or `procurement/config/rules.toml`. Verify repository and database state again before acting.

**Operating process:** every coding/review/release session must follow `docs/PROJECT_GOVERNANCE.md`. At each meaningful milestone, this handoff must be refreshed with verified state, tests, readiness gates, material counts/control totals, open risks/decisions, Git reference, and exact next authorization boundary.

## Verified current state

### 2026-12-18 · Reconnect, product selection and guarded browser checks

Use `codex/order-desk-review-20261218`. Codex is the sole writer. The
[continuation manifest](review/2026-10-27-runtime-control-lifecycle/dec18-order-desk-continuation.json)
binds the scans, commits, controls and failures. Use the existing
[plan](superpowers/plans/2026-10-10-hosted-synthetic-acceptance-plan.md)
and [one independent review request](review/2026-10-27-runtime-control-lifecycle/dec18-order-desk-continuation.md).
Earlier entries are historical. Only older unmarked runs still require the
original database time zone. Published, fetched and byte-verified sources follow.

| Change | Commit | Tree |
| --- | --- | --- |
| Baseline | `1e4a76aa95076cab1035fddafc4741db38d92555` | `e4dcafd9671748f46560ed0384072757908d8127` |
| Reconnect | `2c5e6ef6be338dee425f72016e879b4e7ba53384` | `c25a62973ad0bd7daac0ee6dcee96fe5af959ace` |
| App | `371a2c4575627f9115539b2407363e255b9e967d` | `ea7ce9a46b9b914f8b7eaf1c026278244c4688fe` |
| Browser audit | `c48f8d3f8583556c91c327febb1d2e1f586a4332` | `499cf5ea003d245d685a524e10a8068f87d87a32` |
| Cleanup and final material candidate | `fb0923c6073b45583cda7f048dc174c103eeae3c` | `a1d5ba9b61623dbf798aec2a0183afe443e4a8a0` |

**Application.** The authenticated local desk offers checkboxes for a complete
attested synthetic catalog of at most 100 products. The desk shows names, sizes and
SKUs and verifies each exact Variant ID. It rejects stale choices and mixed
entry. Larger catalogs keep manual IDs. Run history shows remaining
blockers. Draft review distinguishes quoted cases, loose units and fees.
New runs preserve the same input hash on reconnect across five tested time
zones. Old runs retained their original bytes and refused a different zone in
the compatibility probe. Changes to the synthetic stock or price inputs still block review.

**Local proof.** The reconnect tree passed 270 focused checks and 10 startup
checks. The app tree passed 272 focused checks and 10 startup checks. A
six-product V2 browser run produced 4 decisions, 2 exclusions, 2 DRAFTs and
3 lines. Southern $180 plus Western $102 and one $7 fee yielded $289. The two
CSVs and 14-entry packet matched across restart, a distinct restored cluster
and its restart. The separate one-vendor edit yielded $60. These were synthetic
loopback fixtures, with a TCP-only adapter for the demo database launcher.

On a fresh checkout of the final material commit, the frozen lock and local
package cache reproduced the six-product result in Chromium 156. Business
totals, reviews and exclusions matched. The 14-member packet and both CSVs
matched by hash across four downloads within that run. This was a new
checkout on the same host, with the same local TCP adapter.

On the browser repair, two mobile Chromium sessions used 31 synthetic
connections across five zones. A confirmed edit caused a stale acceptance
to return HTTP 409. Repeated confirmations and builds left two decisions, two DRAFTs,
$150.01 merchandise, $5 fee and three matching files across sessions. An
in-process gateway test verified the exact signed bodies for manual entry,
7 choices and 100 choices. No hosted worker was involved.

**Validation.** The private audit now verifies an inherited socket guard and
opens its separate test page blank until the guard is active. The three synthetic
cases passed in Chromium 143, 156 and 158. Node syntax also passed.
The 156 browser module had 15 passes and 2 Git ownership errors. Startup
passed 10/10 on the material repair. These groups overlap.

**Cleanup.** An early source refusal and an injected cleanup error left both
private staging directories. The final repair attempts both cleanups, pins
the directory identity across one retry and still reports failure. A lasting
refusal can leave the affected directory for guarded recovery. The focused
group passed 44/44, including nine cleanup cases. Startup passed 10/10.
No hosted release was staged.

**Authoritative runs on separate source trees.** Each wrapper exited 1.
The browser fix cleared the timeout. The cleanup repair cleared one failure
and its four new regression tests passed. Counts are per run.

| Source | Discovered | Executed | Passed | Nonpassing methods | Failure events | Error events |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `371a2c45` | 2,820 | 2,789 | 2,748 | 41 | 18 | 29 |
| `c48f8d3f` | 2,820 | 2,789 | 2,749 | 40 | 18 | 28 |
| `fb0923c6` | 2,824 | 2,793 | 2,754 | 39 | 17 | 28 |

Three class setup errors per run left 31 methods unexecuted. One method
had four failing subtests. The final source passed all 73 Monday workflow,
39 PostgreSQL mapping, 42 price book, 35 PO ledger and 49 gateway methods.
The remaining failures include trusted Git and ownership checks, the /run
owner, source binding and local socket permissions. PostgreSQL started on
loopback TCP, but the three staging fixtures required filesystem sockets.
Neither the affected downstream checks nor a hosted run can be called passed.

The full gate remains blocked. Hosted evidence and CI are unproven. GitHub
reported zero push and pull-request workflow runs and no commit statuses for
the four material commits. No dispatch or PR created. The evidence-only
descendant receives no test verdict. The temporary test servers, synthetic
secret roots, downloads and databases from the runs were removed.

**Next actions and limits.** Run on a supported isolated host with the required
trusted ownership, system paths and socket support. Obtain the independent
review in the linked brief. No callable Claude or specialist review channel
was available. Prior external findings remain scoped to their exact commits.
All 82 public objects matched their hashes and sizes, totaling 179,277,768 bytes. This is
volatile storage. Zero were uploaded. A trusted conditional writer is still
unavailable. Follow the [existing storage authority](review/2026-10-27-runtime-control-lifecycle/nov3-storage-access-and-authority.json)
to create missing keys only and verify a fresh download of all objects.
Keep the recovered original signed index and pins. No repeat storage approval.

After storage verification and independent signature review, confirm current
trust and freshness and obtain explicit owner approval for native installation.
Target measurements and hosted proof still require those prerequisites. No live price,
inventory, commercial inputs or purchasing readiness was established. No
merge, deployment, operational release, supplier transmission or Shopify
change. Phase 6 remains paused on published-production Phase 4.

### 2026-12-18 · Monday order desk and recovery of the original signed index

Continue on `codex/order-desk-review-20261218`. Codex is the sole writer.
The material source was published and fetched back at
`becee204ea0b6a6950ea9f20d841c515339d33ee`, tree
`f2fb5b92221f080724eb738f8e425692e69ec209`. Its parent
`467c7f67a5c5a97e4e7b3bd6538d2f2625fe58e5`, tree
`3e495186074a46ad258bce2d4a0bc285a2cb4c06`, descends from
`c24fba8c9e9938964391b18eae123e765b9ec9fc`. This incorporates the earlier
retention checkpoint. October governance adoption verified at `d2c22ad6`.
See the [existing plan](superpowers/plans/2026-10-10-hosted-synthetic-acceptance-plan.md),
[validation evidence](review/2026-10-27-runtime-control-lifecycle/dec18-order-desk-evidence.json)
and [one independent review request](review/2026-10-27-runtime-control-lifecycle/dec18-order-desk-review.md).
This documentation and public metadata descendant has no inherited test verdict.

**Local application.** The authenticated order desk shows the item, supplier,
pack, frozen forecast and net need. It requires an explicit decision. An ACCEPT
that conflicts with entered cases or loose units now refuses before preview or
commit. The DRAFT preview reconciles each vendor against reviewed identities,
quantities, prices and fees. The calendar check in the local single-vendor audit
now uses the test database date. No change to offer eligibility or cutover.

**Verified on the material source.** Python 3.13.5, PostgreSQL 16.14, disposable
loopback fixtures, Chromium 143. Local focused 265/265 and startup 10/10.
The V2 browser run verified 3 batches, 7 mapping decisions, 5 selections, 2
excluded blockers, 4 item decisions, 2 DRAFTs and 3 lines. Southern $180 plus
Western $102 and $7 fee equals $289. Source restart, distinct-cluster restore,
recovery restart, 2 CSVs and a 14-member review packet reconciled. The separate
single-vendor run confirmed a $60 material edit and restart. A separate phone
and desktop check at 320, 390 and 1280 px produced $155.01 across two DRAFTs.
These populations overlap. They do not establish hosted or commercial readiness.

**Limits.** The parent application tree's authoritative run was non-green.
2,813 discovered, 2,782 executed, 2,728 passed. The 54 nonpassing methods
produced 19 failure and 38 error events. Three class setup errors raised total
errors to 41 and left 31 methods unexecuted. The final delta has focused,
startup and browser results only. Test directory modes, unavailable system
Chromium, trusted Git and utility ownership, /run ownership, source binding
and AF_UNIX are detailed in the manifest. With normal creation permissions,
11 of 21 affected methods passed. A separate TCP-only fixture rerun reached
20 of 31 database methods and passed 18. Backup and transfer setup refused
the Git executable ownership. The dependent price assertion saw 9.5000
instead of 30. Eleven transfer tests were still unexecuted. A real Chromium
rerun passed two browser methods and timed out on nested targets.
Keep the full gate open on a supported host. No test floor or safety check changed to force a pass.
The two New York stock tests that require literal UTC evidence failed during
development and passed on UTC. A separate New York two-location probe kept
the original 2 units after recapture of 17 and exported the correct UTC instant.
Keep the database zone consistent across a run. Switching it mid-run still
refuses replay. No old hash was rewritten. The demo launcher used disposable
loopback TCP and UTC because Unix sockets were unavailable. Test clusters,
synthetic secrets and temporary downloads were removed. No new CI or workflow
dispatch. No independent Claude or specialist verdict on the order desk.

**Original metadata recovered.** The
[public input receipt](review/2026-10-27-runtime-control-lifecycle/dec18-public-input-recovery.json)
supersedes the local missing-byte conclusions below. The
[October 29 updates index](review/2026-10-27-runtime-control-lifecycle/noble-updates-8e3c832a-Packages.xz)
matches the existing `8e3c832a…` pin and signed release. Local gpg 2.4.7
verified the two original releases and the separate November candidate. The
original indexes matched 18/18 base and 47/47 updates package records including
full stanza hashes. All 66 artifacts matched, including the Python publisher
digest. Retain the original pins. The proposed November metadata substitution
is unnecessary and remains unadopted. Target gpgv and current revocation
freshness remain unproven. No installation or runtime authority follows.

**Next actions.** All 82 objects in the unchanged November package were verified
in disposable local storage, 179,277,768 bytes. The recovered original index is
separate public Git evidence. No vendor executables were added to Git. The
authorized Railway folders were empty on readback. No conditional writer was
available. Zero bytes were sent and fresh download was not run. Use the existing
[storage authorization](review/2026-10-27-runtime-control-lifecycle/nov3-storage-access-and-authority.json)
in a trusted transfer context. Verify exact IDs and prefix, create only missing
keys with `If-None-Match: *`, refuse conflicts and freshly download and verify
all 82 objects. Use the exact original index from Git alongside those inputs.
No repeat storage approval, credential disclosure or second login.

Obtain the independent November signature-status and order-desk verdicts in the
linked brief. No callable Claude Code channel was available. Keep the existing
external findings scoped to their targets. Only after the retention and signature
prerequisites pass bring the outstanding trust, freshness and native installation
decision to the owner using the original pins. Target timing, cleanup, M1,
hosted worker and browser proof remain open. Phase 6 is still paused on
published-production Phase 4. No phase transition, merge, deployment, private
business inputs, real supplier action or Shopify change.

### 2026-12-18 · Storage identity verified, retention still incomplete

Isolated documentation checkpoint on `docs/retention-checkpoint-20261218` from
`c26c3364e15e3a808379d723006ab1a3ee70f2c3`, tree
`b46bbe544029deb9d27596db72750aeb50c2d8bc`. Codex is the sole writer of this
checkpoint. The active writer must reconcile it. No application, workflow,
phase, environment policy or accepted input changed. The five process files
from `1f4ac6da5fea108d48d8c746ac06e0d3ac586c1a` match the active tree
through adoption commit `d2c22ad617e32dca56d932d56bd84cdcaeb543f5`.

The immediate gate is durable storage and independent download of the frozen
runtime evidence. See the [read-only inventory](review/2026-10-27-runtime-control-lifecycle/dec18-retention-inventory.json).
Authenticated Railway reads matched the approved IDs and bucket name.
The authorized prefix and its SHA-256 folder each returned zero files and
zero subfolders with no further page. This observation supersedes the prior
access limitation for listing only. No credentials were retrieved, no
objects were uploaded and no remote bytes were verified.

The original manifest still binds 82 objects totaling 179,277,768 bytes.
Ten objects including the manifest matched directly from Git, and two
original clear payloads matched by size and hash. This is no new signature
verdict. This workspace lacks 70 objects, including the exact November 3
replacement release and index. Historical receipts cannot supply those bytes.
The available connector cannot conditionally upload objects. No second login
was started. The prior cache was absent. No service or persistent resource
was started for this check.

Next, use the existing approved transfer environment. First recover the fixed
November 3 release and index and check their exact pins. Do not substitute a
newer index. Verify all 82 objects locally, recheck the destination, create
only absent keys with no overwrite, refuse conflicting bytes, and independently
download and verify the full set. The 200 MiB limit and storage approval stand.

The [narrow Claude Code review](review/2026-10-27-runtime-control-lifecycle/nov3-signature-status-candidate.md)
of `216169bf..fb2dc86` is still pending. No reviewer was invoked.
The frozen material target and its historical validation are unchanged.
No authoritative suite, startup, hosted acceptance or live purchase gate ran
on this documentation branch. Present the existing combined decision only
after both prerequisites pass. No installation, activation, credential release,
deployment, merge or purchasing authority follows.

A separate offline design preview used only synthetic values. Checks covered
729 decision combinations and browser review through three vendor drafts.
Those checks apply only to the mockup. No product data, preview assets or
application changes are included here.

### 2026-11-03 strict signature-status repair; retention access boundary

Published/tested implementation `fb2dc86a43330f13376369c59db815dd03eb4d70`, tree `4fd42f3c33ccd5abcb923239bbee6d2a02ae6373`;
ordinary branch-only push and fresh fetch verified. Main/PR24 unchanged. Current
packet: `docs/review/2026-10-27-runtime-control-lifecycle/nov3-signature-status-candidate.md`.
Full owner-supplied Claude216169bf report retained; signed-payload parsing accepted,
replacement metadata independently verified, and supplied3ed carry-forward mapping
recorded. Older missing-report notes below are superseded; no repeated old review.

Signature-status P2 repaired pending ONE narrow Claude recheck. Exactly one
GOODSIG/VALIDSIG pair/full pinned signer, revoked/expired/malformed/mismatched
refusals, benign info retained; raw/payload pins and pre-install cleanup unchanged.
Source-bound1244focused,307scrubbed,88related,10startup passed; populations overlap.
Discovery2808/137modules is not execution/full-suite PASS. Actual localgpg2.4.7
verified three retained releases plus47replacement records; current targetgpgv
NOT_RUN(absent), real expiry/revocation testing NOT_RUN, freshness not established.
Full/native runtime and canonical workflow remain NOT_RUN/OPEN; limits/M1 unchanged.

Same82-object179277768B package revalidated locally, unchanged manifestd8ce40daf…
(full SHA in packet). Authenticated Railway/S3 transfer unavailable: no active login,
usable connector/CLI/config/env context;0uploads/0remote verified bytes. No duplicate
login or auth material created. Exact approved storage identity cannot yet be
remotely authenticated; storage authority persists and must not be requested again.

Exact next action: use an available supported trusted transfer context to verify
exact approved IDs/prefix, conditionally retain/reuse82objects and freshly download
all bytes in an isolated context. Obtain narrow Claude216169bf..fb2dc86 review;
no callable Claude channel/no automatic review or resumption. Then present the
single exact replacement-metadata adoption/native-installation decision from the
existing complete packet. Do not silently adopt4292c6f6/5f4cbfd1 pins. No remaining
independent code defect in this narrow delta is known; authentication, external
review and later owner installation decision block dependent effects. Installation,
activation, credential release and purchasing remain disabled. Application source,
lockfiles and canonical PHASE_STATUS unchanged. Historical evidence below retains
its original executed/reviewed scope and failed gates.


### 2026-11-03 signed-payload repair and verified replacement metadata

Published implementation `216169bfe82a4275ac78fcb54a716d400fe564c8`, tree `26ac6ec1743769085ea556a2392098bf63496e0c`; ordinary branch-only push
and fresh fetch verified, main/PR24 unchanged. Current packet:
`docs/review/2026-10-27-runtime-control-lifecycle/nov3-retention-provenance-candidate.md`.
Verifier now parses only gpgv-emitted signed bytes after raw/signature/signer and
existing plaintext-digest checks. Six causal negatives/positives added; no accepted
artifact/version/file or metadata pin changed. Source-bound1235focused,298scrubbed,
88related and10startup passed; groups overlap. Discovery2799/137modules is not
execution. Full authoritative/target runtime remain NOT_RUN. All limits unchanged;
M1 before account mandatory. Static phase152245797B/976entries is not memory proof.

Exact original8e3c updates index remains unavailable after bounded NEW snapshot
path attempts. Actual replacement index4292c6f61b84c8685c73f6db585fce9974f293a0e62fb070a4c7a2572e333996
is bound by signedRelease5f4cbfd1daf09c5c6af3eeb67fe923b15010f28d9189b64995e2c0f68eec7b77.
Installed gpg2.4.7 and protected pinned public key verified signature and emitted
payload. All47six-field tuples AND full stanza hashes match unchanged accepted
records; all66artifact/file identities preserved. This is a real proposed metadata
replacement, NOT adopted source pins or target gpgv/runtime execution.

Owner explicitly authorized retention only in existing Railway project5bdb474a…,
environment5d8f28f5…, bucket9d7e0ef1… /migration-private-artifacts under
native-runtime-evidence/,200MiB maximum, ordinary existing-plan usage charges.
Exact IDs/full restrictions are in nov3-storage-access-and-authority.json.
No callable Railway/S3 connector, local Railway/rclone auth or populated provided
AWS credentials exist. IDs match owner/historical records, not authenticated remote
proof. **0objects uploaded; fresh bucket readback NOT_RUN.** No secrets requested,
no unrelated prefix/service/database touched. All66public artifacts were recovered
locally;82planned content-addressed objects including public metadata/manifests
sum179277768B. Cache is disposable, not durable retention. No WORM claim.

The owner references a complete Claude report for3ed8222, but the text/dispositions
were not supplied or found in current evidence. One missing-text request is pending;
no repeated broad review, attribution or closures invented. Historical closures
remain exact-scoped. New signed-payload material needs targeted delta review.

Exact next action: restore authenticated trusted transfer access (not new storage
permission), verify exact IDs/prefix, conditionally retain the82object manifest,
then independently download/hash/size every object from a fresh empty context and
record cleanup. Obtain the missing3ed report and applicable narrow delta review.
One eventual installation decision must explicitly adopt exact replacement metadata
and snapshot/trust policies after evidence is complete. Installation, privileged
runtime, credentials, browser, deployment and purchasing remain unauthorized.
Independent currently executable provenance/code/tests complete; access/review/input
gates remain. No automatic resumption or snapshot persistence claim. Application
source, locks and canonical PHASE_STATUS unchanged.

### 2026-11-01 frozen T1/provenance candidate published and verified

Candidate `3ed8222244cbcac4b982a0116db566fe07839d16`, tree `3c51022c717f730d9d63d7042c4edc1db678ffc0`; normal acceptance-branch
push/fresh fetch verified. main/PR24 unchanged. Review/evidence packet:
`docs/review/2026-10-27-runtime-control-lifecycle/nov1-t1-provenance-candidate.md`.
Claude de4eda5 REQUEST CHANGES is received in full; H1 static/H3 code closures and
H2 repaired scope retained, historical M1/N7 preserved. Same-session attribution
is reconciled. Disclosed prohibited reviewer sudo attempts are excluded from
acceptance. Future read-only review permits no sudo, including no-op commands.

T1 native lease calls12784→1547; cleanup114unchanged. Full66artifact/832stream
unprivileged component10.513303s, streams4.647992s (previous25.452848s), exact
stage/descriptor cleanup. Executed at7a106c1; all measured tool/JSON blobs equal
candidate3ed8222, whose only later changes fix two global test-count assertions.
No target privilege, cgroup/service memory or cleanup-time proof inferred.
Parent independent READY digest now binds child READY and result; final maps
may legitimately differ and must remain authorized. Manifest decoding reused
only within a Stage, with full pinned-byte drift checks and both file hash passes.

Frozen tests1229focused/292scrubbed/88related/10startup all passed; groups overlap.
Discovery2793/137modules executes zero. Earlier7a related86pass/2stale-population
failures retained and repaired without lowered floors. Full authoritative/native
host suite NOT_RUN; unchanged Cloud refusals not replayed. Full static phase
152244619B/976entries includes source/generated bytes, not memory/execution proof.

The installation route now verifies signed release→exact index→exact package
record→all complete artifact bytes before effects, plus selected member/output
checks. Exact noble index retained and18records reverified. Required updates
8e3c832a index remains missing after bounded recovery; no metadata substitution.
66/66artifact hashes verified175344809B, but disposable cache is not durable
retention. No approved binary-storage destination was found or created.

Exact next action: one Claude delta de4eda5..3ed8222, covering T1, provenance,
READY binding and affected closures; obtain exact missing index and durable
retention evidence, or resolve the explicit metadata-only rebaseline/storage
fields in the single consolidated installation decision. No callable Claude tool,
no automatic resumption claim. Independent implementation/local validation for
this delta is complete. Review/evidence/installation authority now block target
execution. All60s/5s/resource limits and M1-before-account remain unchanged.
Installation/activation/credentials/browser/Railway/real purchasing remain gated.
Application source, lockfiles and canonical PHASE_STATUS unchanged.

### 2026-11-01 T1/provenance remediation prepared for frozen validation

Verified starting HEAD `ebc60a254ad7a89db8fb77a6775b7aa13d369a87`, tree
`7ec1395c0936f6131ed4dc64a36c331c2dd29e1c`; no reset or later work discarded.
The complete owner-supplied Claude2.1.316 report against de4eda5 is retained in
`docs/review/2026-10-27-runtime-control-lifecycle/external-review-de4eda5-owner-report.md`.
H1 static graph and H3 code CLOSED there; H2 REPAIRED with READY digest P3.
M1/N7 and prior closures keep exact scope. Same-session/model/effort attribution
is now reconciled; historical missing-attribution notes below are superseded.
Reviewer-disclosed prohibited sudo attempts are excluded from acceptance evidence.
Future read-only reviewers must not run sudo, including no-op commands.

T1 implementation batches exact native operations and removes redundant ancestor
refreshes, retaining exclusive streams, identity checks and sticky uncertainty.
Full-manifest lease trace:12784→1547native calls; cleanup114unchanged. Stream
selection decoding is now once per Stage, with full pinned-manifest byte checks
before/after every stream and unchanged two-pass file hashing. READY digest is
independently observed by the parent and must match the child's corresponding
claim; final mappings may legitimately differ and remain separately authorized.
The provenance route now re-derives signed release→exact index→exact package
record→complete artifact bytes before installation, then verifies selected members.

Blocking evidence: exact noble-updates index8e3c832a not recovered after bounded
publisher/snapshot/cache attempts. Exact noble2a6a199e index retained. All66fixed
artifacts175344809B fetched/hash-verified, but only disposable cache exists;
URLs/current retrievability are not durable retention. No storage resource was
created. These blockers remain explicit in the single eventual installation
contract decision; no trust waiver, substitute metadata or version refresh.

Next: freeze and validate the complete candidate, measure optimized unprivileged
staging/stream cost, publish source-bound evidence and one targeted Claude delta
from de4eda5. Target privileged timing/memory/service/PG/cleanup NOT_RUN. M1 before
account remains mandatory; work60s/cleanup5s and all resource limits unchanged.
Installation/activation/credentials remain disabled. No canonical milestone,
application source, lockfile, main/PR24 or production action changes.

### 2026-10-31 H1–H3 candidate: published, tested, installation disabled

Implementation `de4eda5fb6d7a8a586f415451dcb2ddc055536e4`, tree `87e35b1f4412c82c9a236801971a26157d3e6996`. Ordinary branch-only
publication/fresh fetch verified; main/PR24 unchanged. This preserves386e5e2 and
reviewed34e8 lineage. Source-bound evidence and the single delta/decision packet:
`docs/review/2026-10-27-runtime-control-lifecycle/oct31-h123-installation-candidate.md`.

The owner-supplied Claude2.1.314 report dispositions are RECEIVED and recorded.
M1/N7 CLOSED and V3 verified at34e8 only; historical closures retain exact scope.
Additional session/model/effort/commands/counts were not included in the available
owner text; one clarification is pending, with no fabricated attribution. New
H1/H2/H3 repairs remain pending independent delta review. H4 is unmeasured memory
risk; the receipt-copy P3 remains an observation, not demonstrated forgery.

Implemented: authenticated libc6 cache successor, derived832-file/66-artifact graph,
explicit NSS resolution, real READY/final map parsing and same-process/source/view
binding before readiness, separate immutable5s cleanup deadline, bounded native
cleanup, original-error retention and safe stage-constructor rollback. The exact
connected dormant entry is `hosted_synthetic_native_route.installation_measurement_entry`:
closed decision gate → installation → protected measurement → validated M1 receipt
before account → same-view fixed-PG service → consumer drain → owned removal.
Collision retries reuse actual readiness with drift checks and the same60s budget.

Frozen validation:1,201focused;264scrubbed;88related in removed clone;10startup,
all passed. Groups overlap. Discovery2,765/135modules is zero execution. Exact
unprivileged cache extraction passed and cleaned up. Full composition is
152,232,841B/976entries including47source files and all generated costs. All caps,
artifact versions, application source, locks and canonical PHASE_STATUS unchanged.
No full authoritative, native memory, protected target view, privileged installation,
fixed PG execution, worker/cleanup lifetime or browser acceptance PASS is claimed.
Known unchanged host refusals were not rerun. Actions API lookup was Forbidden;
only local frozen validation and Git publication are verified for this candidate.

Exact next action: Claude read-only delta34e8..de4eda5 using the current packet;
record its verdict and repair concrete findings. Then ONE owner installation
contract decision covers the exact manifest, protected keyring/fingerprint,
pinned snapshots/provenance limitations, aliases/modes, effects and unchanged
bounds. No routine approval is required for already-authorized repairs; no new
installation authority or future memory PASS is inferred. Review and this single
installation decision currently block target execution; independent implementation
and applicable local validation in this packet are complete. No automatic resumption
claim. Runtime/release/browser, Railway and real purchasing gates remain open.
Saved reusable Start references AGENTS/governance/current handoff; it remains a
draft, not a verified fresh-task restoration. Governance§13 remains adopted.


### 2026-10-30 frozen V3/native candidate published and verified

Implementation `34e8f3ad16ef31e8ecafc2d915b76f16a9571b98`, tree `5d300467117ce3e577c72c92068a13970aa1826f`; ordinary acceptance-branch push and fresh
fetch verified, main/PR24/recovery unchanged. Existing review packet now identifies
this exact material and `oct30-v3-native-evidence.json`. Evidence follow-up is docs-only.
V3 changes only PG_PHASE aggregate to167,772,160B. All other approved limits, versions
and artifact hashes remain. No application source/lockfiles/PHASE_STATUS changes.

1,159/1,159 focused locally and GitHub;222scrubbed,88related and10startup passed.
2,723/134modules discovery executes zero. Complete static bundle152,170,928B/972entries
includes45source files and all generated costs. Synthetic same-sized codec measured
495,792,128B conservative RSS+memfd envelope with exact descriptor cleanup. Neither
result is actual native target capture or service memory proof. GitHub run41050805200
refused native inputs before capture, with0accounts/privileged processes and cleanup.
Full authoritative and fixed PG/cgroup/browser acceptance remain NOT_RUN/NON-GREEN.

Dormant native child/service binding and importer cleanup are implemented/tested,
including M1 before account creation, protected backing plus loaded mappings, exact
parent-held view, sealed-FD transfer, and source-bound pre-READY drain. Unknown
resource/lost creation acknowledgment stays quarantined; no risky cleanup retry.
New delta still needs Claude review. Native installation APIs remain unconditionally
inert and complete executable installation pin/provenance disposition stays gated.
No source-review approval, live memory fit or containment closure is claimed.

Exact next action: Claude read-only review of e5e8..34e8f3a using the existing
packet; record actual verdict and repair its concrete findings. Then present the one
exact native-manifest/provenance/effects installation decision, without activating
unreviewed or unresolved inputs. Existing bounded credential-free proof needs no
second routine owner approval once its applicable prerequisites actually pass.
Current real host work is blocked by review/installation/native trust, not by capacity.
The saved Start draft remains distinct from a published/fresh-restored snapshot.


### 2026-10-30 approved PG_PHASE_V3 and dormant native execution handoff

Verified continuation base: `5b8dc5425cbb5d087c79beab4d6c2e467b29a92b`, tree
`4521e0bddd14c9a4c42babef81b011bd4a9b19db`. This descendant implements the owner's
160MiB PG_PHASE-only decision and continues the measurement/service and importer/
cleanup work; no prior source is reset. All other resource and artifact pins remain.
Actual implementation identity and frozen measurements are recorded by the next
source-bound evidence follow-up; do not attribute dirty-worktree tests to this base.

The V3 policy is enforced in composition, pre-account capacity, verify/adoption and
receiver paths, with legacy-label and wrong-policy refusals. Complete source projection
now includes the proposed inventory. New native-only importer/cleanup code is dormant;
root0700 backing, fixed streams, per-artifact stage retirement, typed consumer drain,
sticky uncertainty and exact deletion prevent guessed cleanup. The fixed measurement
child and later service bind the same source/view/interpreter, kernel process identity,
loaded mappings and sealed capsule; M1 remains before account creation. Pre-READY
source-bound refusal has bounded read-only drain, unknown setup stays quarantined.

Focused validation continues; one wrong ns._require call was found by the full focused
group and repaired. No full-suite or supported native execution PASS is claimed.
Preserve prior e5e8/a04ef frozen review and exact historical Claude closures. New delta
review remains pending. Actual provenance/trust-root/freshness disposition, complete
installation pin, single installation decision, target memory/live lifecycle and release
requirements remain gates. No privileged/native activation or credentials are enabled.

Reusable Start remains a saved/readback-verified draft referencing AGENTS, governance
and this handoff, not a published or fresh-task-restored snapshot. Continue validation,
freeze/publish exact candidate and one combined delta packet. Canonical phase status
and business readiness do not change; Railway/production/purchasing stay unauthorized.


### 2026-10-29 authenticated libpq normalization descendant

Latest verified published implementation `052aa93292a9eb462564039a0b645313e0494b28`, tree
`8777e880c3799b1aaf3e7aaf33f1f4977927530d`. Artifact evidence justified a further independent
repair: use the exact approved libpq loader alias.so.5 and0444mode, preserving
physical.so.5.16member, artifact/content hashes,354,488bytes and all versions/limits.
Change-control identity: BUFFALO_SELECTED_LIBPQ_LAYOUT_V1.183affected scrubbed and
10startup tests passed; discovery2,684/132modules is not execution. Full parent
local focused evidence remains at63e2c54. GitHub run40952484457 passed1,120/1,120 at052aa93, then native-input trust correctly prevented actual capture. No account/privileged process was created and FD inventory matched; whole-service memory and integrated acceptance remain unproven.

Combined review package is updated to this descendant, while e5e8/a04ef remains
unchanged. No Claude verdict is invented; actual e5e8full report is still missing.
The new128MiB/native-file contradiction remains:149,540,145logicalB before source.
A concrete PG_PHASE-only160MiB successor decision has been requested under the
owner's explicit limit; no response, new cap or installation permission is assumed.
The existing native proposal contains the exact artifacts/effects/limitations.
Native child/service transport and installer/cleanup executor remain incomplete;
no all-independent-work-finished claim. Exact next action after a capacity decision:
implement only the approved versioned policy if granted, then finish the existing
fixed view/measurement transport and combined delta review before installation.
Until then preserve source/evidence, review package and dormant gates. No privileged
activation, credential release, production, deployment or purchasing action.

### 2026-10-29 frozen memory/native successor published

Verified implementation `63e2c5421374c391eb9af9c00fb00227c8b90599`, tree
`a359999f65532f4c0ef38d318f90039856e2da5e`, ordinary single-branch push and fresh remote fetch.
Source/evidence and protected-ref readbacks are indexed in
`docs/review/2026-10-27-runtime-control-lifecycle/oct29-memory-native-evidence.json`.
This follow-up is documentation/evidence only; its Git tree is separate.

Frozen validation:1,118focused locally and on GitHub run40951578086,181scrubbed,88related and10startup passed;
2,682tests discovered/132modules, not a full execution. Actual authenticated
Python staging/65ELF parsing cleaned exact646files and restored FD inventory.
Current combined review packet is prepared at the existing README. It is not a
Claude review execution/approval, and e5e8/a04ef is preserved.

Capacity now refuses from authenticated pinned metadata before proposed native
install/view/measurement effects.149,540,145logicalB;149,303,529physical-lower-boundB
exceed134,217,728 before source/generated costs. No cap, dependency or production
setting changed. A newly scoped capacity decision is needed;160MiB PG_PHASE-only
is proposed in the existing contract, not implemented. Installation remains a
later single manifest/review/effects decision. Native transport and cleanup executor
remain incomplete, not writer-certified. Do not claim definition-of-done B.

The final GitHub inventory read132files/66package claims in17.61s. Host PGDG16.15 server/client and libpq18.6 differ from selected Ubuntu16.15. Keyring digest matches but mode0777 remains untrusted. Capture returned REFUSED_NATIVE_INPUT_TRUST with zero accounts/privileged children and matching FD inventory. This is not owned-service or memory proof.

Exact next action: read the prepared e5e8..63e2c54 delta and actual e5e8 report;
resolve the fixed-input/cap contradiction before trying live capture/installation.
Continue independent authorized repairs without reopening old reviews or routine
process approval. Current activation/credentials stay disabled. Full authoritative
validation, owned-service runtime/cleanup and integrated acceptance remain unproven.

### 2026-10-29 M1 repair and authenticated native-capacity contradiction

Latest verified published implementation before this descendant:
`652842794f02f9d41f05d61097a7332a20e3f3b2`, tree
`cbce8d02c63173f23df4b292bc17cfb60035bfda`. Its GitHub run40948776586 passed
1,111/1,111 focused tests; fixed native metadata still refused actual capture.
Previous3251 froze the memory repair with1,103focused,166scrubbed components,
88related and10startup passes. These are component evidence, not a full suite.
New changes in this descendant require their own frozen validation/publication
receipt; do not attribute uncommitted tests to6528427.

M1's actual pre-account deciding path now requires its own source/runtime-bound,
validated capacity+memory+adoption+cleanup receipt before AccountLease.create.
Missing, malformed, altered, stale or Boolean evidence refuses. Streaming codec
preserves canonical hashes and the existing conservative memory formula. A120MiB
synthetic codec comparison reduced the conservative sum from542,486,528B to
416,731,136B; this is not target PG capture or measured service memory. N7 polls
exact delayed unit collection within its existing deadline. One shared60s budget
covers initial binding, capacity/memory, source rehearsal/drift and ownership
collision attempts; stage timing is separate from cleanup reap grace.

Authenticated prospective inventory now lists66exact artifacts (Python plus65
Ubuntu package records),831logical native files/149,540,145B. All122target library/
data observations match62exact signed-index-bound Ubuntu package payloads. The
approved Ubuntu PG16.15 build is retained; GitHub's installedPGDG16.15 is different.
Even physical dedup leaves149,303,529B, above the approved134,217,728B cap by
15,085,801B before source/generated files. Code-pinned static capacity preflight
refuses proposed install/view/measurement paths before effects. No budget increased.
The full file/artifact graph is evidence, not a completed or installable worker root.

Unprivileged staging now enforces cumulative byte/file bounds across artifacts,
counts alias outputs and cleans owned resources on overflow. Actual fixedPython
646-file materialization/cleanup was tested separately. Remaining native work is
explicit: final libpq logical-name/mode reconciliation, native installer/cleanup
executor, complete per-file protected view and exec-surviving pre-account-child/
service binding. Current helpers do not establish those properties. Capacity
change-control is a newly demonstrated authority boundary; installation remains
a later single explicit decision with manifest/review/bounded effects.

Frozen e5e8/a04ef target stays unchanged. The owner's received summary adds M1P1,
N7delay and acceptedN10retry; actual e5e8review attribution/commands/results/text
are missing from this task and are not invented. N10's historical retry acceptance
is separate from the new shared-deadline repair. All changed material remains
PENDING independent Claude review. Internal evidence does not close that gate.

Current packet: `docs/review/2026-10-27-runtime-control-lifecycle/`,
`oct29-memory-native-evidence.json` and updated native-input proposal. Keep
privileged activation/installation disabled and credentials withheld. Exact next
work: freeze and verify this descendant, complete bounded target readback, and
publish the source-bound combined delta/evidence. Resolve the authenticated fixed-
input/cap contradiction before attempting any live native installation/proof.
Runtime/control-exclusion/external-cleanup/sentinel/release and browser/BackupV2/
APPLY/DRAFT/packet/restart/restore remain OPEN/NOT_RUN. Full authoritative native
suite remains NOT_RUN; do not repeat the unchanged Cloud pg_dump refusal.
No canonical milestone changed; PHASE_STATUS, app, locks and protected refs stay
unchanged. No Railway/production/commercial readiness or automatic resumption claim.

### 2026-10-29 process adoption during memory/native-input repair

Adopted the exact five-file documentation-only delta from owner-approved
`1f4ac6da5fea108d48d8c746ac06e0d3ac586c1a` on
`docs/agentic-execution-20261029`. Verified all four prior instruction blobs match
our current lineage, the fifth file is new, and no executable path/mode is in that
delta. Applied without merge/reset or overwriting ongoing implementation work.
Actual implementation HEAD at adoption: `44fee111045fd56c463958674480c7fb2bb81711`,
tree `8434b445dcb712b3af455e44fc6dcb68e82b8424`; M1/native-input source edits were
still uncommitted and are not attributed as tested to that HEAD.

Section13 now governs checkpoint-and-continue within the existing Risk3 scope.
Current objective remains memory readiness before account provisioning, bounded
streaming, cleanup/deadline repairs and the dormant fixed native-input successor.
Frozen e5e8 implementation/a04ef evidence remain unchanged. The owner's latest M1
instruction refers to a Claude report; the actual e5e8 report text/attribution,
commands and original failing measurement have not been supplied to this task.
Do not invent its accepted dispositions; keep previous actual reviews scoped.
Current repairs require their own combined delta review; native installation,
privileged activation, credentials and deployment/purchasing remain gated.

The reusable cloud Start draft was shortened to read AGENTS.md, current governance
and this handoff instead of copying stale counts/reviews/process. Install/network/
secrets were not changed. Saved draft is not a published snapshot or a tested
fresh-task restoration. Next action: finish current causal tests and native-input
wiring, freeze exact source, measure memory and publish the source-bound packet.

### 2026-10-29 internal review recorded; native-input proposal made concrete

The latest report is recorded as **INTERNAL CODEX REVIEW ONLY** in
`docs/review/2026-10-27-runtime-control-lifecycle/oct29-internal-codex-review.json`.
The internal audit was not repeated. Its prior151 attempted/149 passed/two
review-restriction errors and12 mocked B1 probes remain internal observations;
they do not close the independent gate. Actual Claude delta review is still
REVIEW_PENDING. B1/B2/N7/N8/N10 and historical external dispositions are unchanged.

Frozen Claude implementation remains `e5e8a337476b7e0ffa678627e84c2b5ce82a744a`,
tree `c73e1dbb9d57e59792b9fb449575b07033244476`; its exact frozen evidence checkpoint
remains `a04ef478ced5f992156784a26de43827a8e7115b`, tree
`f037f46393b9bcea6500021545042d053102b4ee`. This descendant records proposal/evidence
only and does not replace the target or modify the frozen review packet.

`native-input-provisioning-proposal.md` in the same packet directory now specifies
exact versions/artifacts, publisher trust, the complete required input rules,
proposed owned paths/host effects, ordering, measurements, negatives and cleanup.
`native-input-artifact-evidence.json` separates verified facts from missing target
identities. The full Python3.13.5 Ubuntu24.04 x64 archive from actions/python-versions
release3.13.5-15601068749 matches publisher hash
c12a003f80a8cb0df9fa15aee369ab5c9512976edff9405dded164e2c6922e1b.
The PG server/client/libpq16.15-0ubuntu0.24.04.1 payloads match Ubuntu's signed
index. This was bounded public download/static inspection only, no artifact exec.
Python signed build provenance, installed target equality and the complete exact
transitive package manifest remain missing; no dependency version was selected
from a moving index or accepted pin changed.

A concrete additional compatibility issue is now demonstrated: Python and
libpython in that authenticated archive have absolute DT_RUNPATH, which the
current parser refuses. Also moving the whole operator into a protected mount
view would violate the existing original-host namespace ownership scan. The
proposal identifies an exact artifact-bound search-policy decision and a fixed
capture-child/service input-view handoff; neither is approved or implemented.
The existing combined V2 root is retained, not the rejected PG-only redesign.
No shared chmod/chown, existing-writable-input trust, privileged installation,
new resource limit or activation change occurred. Full archive extraction would
exceed256MiB; capture and whole-service memory fit remain NOT_PROVEN.

Next executable preflight is the bounded read-only actual-target file/package
inventory and reconciliation against authenticated artifacts; existing public
reports lack it. Resolve the exact input-contract incompatibilities before any
provisioner implementation/activation. Record Claude's actual e5e8/a04ef result
when supplied and repair its specific findings within authority; do not repeat
this internal audit. Applicable review and native prerequisites still gate the
already-authorized bounded proof, without a second routine confirmation when
they pass. Privileged activation/credentials remain disabled, live execution and
integrated acceptance remain NOT_RUN/NON-GREEN. Phase numbering, source, tests,
locks, workflow and all production/commercial boundaries remain unchanged.

### 2026-10-29 B2 implemented; exact GitHub native-input trust blocker

Frozen published candidate `e5e8a337476b7e0ffa678627e84c2b5ce82a744a`, tree
`c73e1dbb9d57e59792b9fb449575b07033244476`. Ordinary publication/fresh fetch and unchanged
main/PR24/recovery identities are in `docs/review/2026-10-27-runtime-control-lifecycle/oct29-b2-evidence.json`. This follow-up
adds documentation/evidence only; its tree is separate and is not a tested source.

Owner-approved `BUFFALO_B2_PG_PHASE_CAPACITY_2026_10_29` is implemented as sealed
`BUFFALO_HOSTED_POSTGRES_PHASE_RUNTIME_V2`:134,217,728 aggregate regular bytes
only for the composed PG phase. V1 retains its historical80MiB meaning and is
refused by V2 receivers. Other-policy/per-file80MiB,3,000 entries,256MiB/pids2
child,512MiB/tasks64 aggregate,20s namespace and512MiB codec bounds are unchanged.
Producer/receiver checks bind the policy inside canonical sealed bytes; relabeling
cannot promote another bundle. Codec copies and owned input lifetimes are bounded
without changing wire bytes or hashes. The owning phase closes both input memfds
before combined sealing; borrowed component helpers retain caller ownership.

GitHub run40913301918 executed1,054/1,054 focused tests with zero failures/errors/
skips. Local frozen affected199/199 and startup10/10 passed. Discovery2,618 across
131 modules executes zero tests. Earlier1dfd normal/scrubbed1,048, related88,
price17 and snapshot20 remain attributed to1dfd. Its first hosted run failed one
mocked-memory fixture (1,047 passed/1 failed); the failure and repaired hermetic
fixture/overflow negative are retained. No full authoritative PASS is claimed.

Actual target input trust is disproven: selected Python3.13.5 files are UID1001
beneath writable `/opt`/toolcache ancestors; `/usr/share`, PG16 data directories
and required data files are0777. PG executable metadata alone passes, but the
closure does not. Native `read_native` checks remain unchanged. Earlier direct
capture attempts refused; current measurement preflights those fixed paths and
does not repeat either known refusal. Combined byte/entry totals and memory fit
are NOT_MEASURED/NOT_PROVEN. The reviewer's105,340,350B is prior evidence only.

The actual extra `sock_throttled` memory event is now retained under an explicit
V2 parser policy. Six keys stay required; unknown/duplicate/malformed counters
refuse, delta keysets must match, and nonzero socket pressure has a distinct
refusal. GitHub observed zero shared-job deltas; that is not owned-service proof.
Historical Claude event-schema closure remains scoped to the old candidate.
A frozen16MiB codec component measured51,256,490B traced peak versus83,901,933B
baseline, with identical hashes and closed descriptors. It is not phase/service
memory validation. No test account, service, database, browser or privileged
child was created; final descriptor inventory matched.

B1/B2/N7/N8/N10 remain REPAIRED_PENDING_REVIEW. Runtime/control-exclusion/external
cleanup remain OPEN. ONE combined Claude delta since actual reviewed d863 is
ready in the existing review README; no callable Claude tool or new approval is
claimed. Its target is the frozen candidate above. Exact next action: read-only
Claude delta review, plus a scoped provenance-verified native-runtime provisioning
decision. Existing account/source/cgroup authority does not authorize new package
provenance, global permission changes, or trusting copies from writable inputs.
Smallest proposed extension: fixed same-version Python3.13.5/PG16 artifacts,
authenticated publisher digests, a separately owned non-writable native closure,
reviewed native-only provisioning and exact cleanup, within existing budgets.
No such provisioning code/action has been introduced or activated.

After that input prerequisite and applicable independent review close, the bounded
credential-free proof remains already authorized; no second routine approval is
needed. Current bootstrap/credentials stay disabled. Native PG execution, whole-
service resources/cleanup, sentinel/release, browser/BackupV2/APPLY/DRAFT/packet/
restart/restore and full supported authoritative validation remain NOT_RUN or
NON-GREEN. App source,locks,accepted pins,PHASE_STATUS and protected refs are
unchanged. Railway and commercial readiness retain their separate data/authority
blockers. No automatic resumption or production/deployment authority is claimed.

### 2026-10-28 published remediation verified; B2 remains an authority blocker

Latest tested/published implementation `3cbb2d34ed07c182336cfdab4dcbd41fdf4ab06c`, tree
`0cbeccf63ab37d32672a455867086358e2c7b134`, was ordinarily pushed and freshly fetched. Main,
PR24 and the recovery branch remain unchanged. This follow-up adds docs/evidence
only; its tree is separate. No original metadata rewrite or private bundle upload.

GitHub run40699325717/job122854530298 executed1033/1033 diagnostic tests with
zero failures/errors/skips; the review gate then intentionally exited78 and live
PID1 execution was SKIPPED. The exact workflow command separately passed1033/1033
in Cloud; startup10/10 passed at this source. Discovery2597/131 executes zero tests.
Preceding be2d197 passed1024 twice; de34685 passed1033 twice, plus17 price/20 snapshot/
88 related/10 startup. Those remain attributed to their exact sources. GitHub's
failed10af37d run (counts unknown) and edf8d12 run (1032 passed/1 error of1033) are
retained, not overwritten. The latter was a test-only missing interpreter path;
production's identity refusal remains unchanged.

Actual target read-only evidence confirms rootPID1/direct EACCES13, fixed EFI vfat,
stacked autofs/binfmt and an active binfmt FD whose mount identity/type, named
readback and closure were verified. This is not privileged scan/bootstrap/cgroup/
runtime execution. B1/N7/N8/N10 are REPAIRED_PENDING_REVIEW. N2/N3 acceptance, N4
closure and six original no-regression closures remain scoped to Claude's d863
review. N9's native60s full scan is unmeasured. The actual Claude attribution,
finding mapping, necessary delta and exact source-bound evidence are in
`docs/review/2026-10-27-runtime-control-lifecycle/README.md`, `findings.json` and
`oct28-claude-remediation-evidence.json`. No callable Claude invocation is claimed.

B2 remains OPEN:105,340,350 measured bytes versus the unchanged83,886,080 cap.
The concrete PG_PHASE-only128MiB proposal is recorded but NOT_APPLIED; no owner
answer has been received. Existing instructions forbid increasing limits without
that decision. A separate PG-only root is the other reviewer's option and would
require a materially different mount transition. Exact next action: resolve that
specific choice, implement the selected correction, run supported real capture-fit
and focused validation, then obtain the necessary combined Claude delta/activation
review. After applicable review passes, the bounded proof is already authorized;
no second routine owner approval is required. No old review is being re-requested.

No independent executable repair identified in this review remains unfinished
outside that decision/review/target-execution boundary. Privileged activation and
credentials remain disabled. Fixed PG execution, same-generation cgroup/resource/
cleanup, sentinel/release, browser/BackupV2/APPLY/DRAFT/packet/restart/restore and
full supported authoritative suite remain NOT_RUN/NON-GREEN. No native Cloud
pg_dump refusal was repeated. All owned local test checkouts were removed; no
account/service/database/browser or credential was left running. A clean source
checkpoint is not a verified reusable environment snapshot. Application source,
schema/rules, locks, accepted runtime inputs and PHASE_STATUS are unchanged.
Railway compatibility and commercial readiness remain unproven with the existing
business-data, rollover/cutover and purchasing-authority blockers. No automatic
resumption or production/deployment authority is claimed.

### 2026-10-28 actual N8 readback; hosted test assumption repaired

Publishededf8d12199c97ced404b6509f887ab9495abf8a7/treeb384fc232c0f8c825c0aba6bb9d719c31c2f7c06
GitHub run40698861126/job122852876339 observed the active binfmt O_PATH handle,
correct mount ID/type, post-readback and closure. Native ownership scan, fixed
privileged stat, account/bootstrap, cgroup and PG execution remain NOT_RUN.
The same job executed1033 diagnostic tests:1032 passed,0 failures,1 error,0 skips.
The bounded public report isolates a test-only hardcoded /usr/bin/python3.13 path
which is absent on Actions; production correctly refused the interpreter mismatch
before account reservation. The causal capacity test now selects its actual
/proc/self/exe interpreter. The production identity check and rejection regression
are unchanged. No count from the failed run is relabeled passing. The next changed
candidate must rerun focused validation; review and B2 remain blocking.

### 2026-10-28 target mount evidence and narrow N8 repair

Material10af37d4b305b4f7763740affc306a1ade2e6c06/treeaf9d60c3ee3bc456d5e7be9e40324d069fd7c916
was ordinarily published/fetched. GitHub run40696961199/job122846214400 proves
runnerUID1001/rootPID1UID0 and direct IPC/mount namespace EACCES13, plus vfat at
/boot/efi and stacked autofs/binfmt_misc at /proc/sys/fs/binfmt_misc. The old
allowlist refused. Its focused step failed; detailed logs are unavailable here
(API Forbidden/public logs require sign-in), so its actual test counts are UNKNOWN.
The exact focused command passed1024/1024 locally at10af37d. Those runs are distinct.
No privileged proof or later workflow step ran. No known host refusal was retried.

N8 now permits vfat only at the observed fixed EFI path and explicitly scans the
fixed active binfmt mount alongside the original root scan. O_PATH/O_DIRECTORY/
O_NOFOLLOW/O_CLOEXEC, fdinfo mount ID and binfmt fstatfs magic bind its held handle;
inactive autofs, other automounts, wrong identity/type and unknown /proc mounts
refuse. Named/held identity and full mountinfo are rechecked; every exit closes
owned handles, and cleanup ambiguity cannot authorize candidate retry. Hidden
lower autofs is not claimed scanned. Existing trusted-administration/no-overmount
assumption remains explicit; this is not atomic pathname binding. Native scan
bounds and all resource/security limits remain unchanged. Only the read-only
inventory can observe that active handle without sudo/find/account mutation.

A bounded focused-test reporter exposes counts and failure test/type/source-line
identities through public annotations, excluding exception messages, locals and
subtest parameter values. This permits diagnosis of the GitHub-only focused failure
without granting log credentials or activating privileged code.57 affected tests
pass; frozen validation and one changed-candidate diagnostic follow. B2 still needs
the recorded owner change-control decision; no byte limit changed. These repairs
are REPAIRED_PENDING_REVIEW, not externally closed or live acceptance.

### 2026-10-28 Claude d863 review received; specific remediation candidate

Actual owner-supplied Claude review ofd863bc7d/tree31336c2 is REQUEST CHANGES.
`docs/review/2026-10-27-runtime-control-lifecycle/external-review-d863bc7d.json`
records container2.1.312/session_01JyrJEUAi36GJ6AfNcmBBxV/reported configured+served
claude-opus-5-5/high, exact scope,977 executed/966 passed/11 B1 errors underUID65534,
reviewer PID1 11/11, runtime component3/3 and the105,340,350-byte PG phase measurement.
Those are reviewer observations, not this host's reproduction. No cgroupv2/systemd/
GitHub/nativePG/browser/full-suite reproduction was performed by Claude. Six original
closures are kept with no regression atd863; N2/N3 accepted, N4 closed there. N1 is
blocked by B1; runtime/control/external-cleanup remain OPEN. Later descendants are
not approved. No callable Claude channel was invoked.

Specific repairs onb454eea descendants: B1 uses fixed verified native stat for
PID1 IPC/mount identities before/after the ownership scan; native stat joins the
platform-owned executable inventory. Self/initial namespace and IPC failures have
fixed refusal codes; unit tests no longer dereference actual PID1 links. A new
read-only workflow observation reports mount types/stacked fixed mount points and
the non-root/root-PID1 condition before the unconditional review gate. It runs no
sudo, ownership scan, namespace operation or account command. Current allowlist is
unchanged pending actual N8 evidence; no automount is traversed.

N7 now has a separate PRE_ACK_EXIT drain path only after completed canonical
source-validated transport. It requires exact owned accounting identity, actual
unit/path/descendant/process absence, fresh zero-OOM counters and closed descriptors.
READY-bound actors also require terminal pidfds/deleted dentries. Missing generation
staysNone; operation remainsFAILED. Unknown transport/partial binding remains
quarantined. Later account cleanup uncertainty cannot be hidden by external drain.
N10 retries only a typed pre-reservation ownership collision, at most3 candidates,
with one shared60s scan/reservation deadline. This is not an interrupting60s wall
clock bound on all source/native preflight work; original command and job limits
remain. Coverage errors, timeouts and post-mutation uncertainty never retry.

B2 remains OPEN. Exact deduplicated phase size/parent count can now be measured
without creating the composed image, with both input memfds closed. PG activation
checks fit before account creation and binds the measured interpreter to the selected
launcher. A real Ubuntu24.04/PG16 capture-fit driver is available as
`timeout --signal=TERM --kill-after=2s 60s python3.13 -I -S -B procurement/tools/hosted_synthetic_runtime_regression.py --measure-postgres-phase COMMIT`
from the exact detached checkout. It creates only owned memfds; processRSS is not
whole-service memory accounting. Native PG is absent in Cloud; that real test is
NOT_RUN here. The synchronous library measurement is not a service memory proof.

`b2-budget-change-control.json` proposes128MiB for PG_PHASE only, preserving all
other80MiB bounds,3000entries, child256MiB/pids2, aggregate512MiB/tasks64 and20s.
Owner decision is pending; no limit was changed. Multiple codec buffers mean that
byte fit alone does not prove aggregate memory fit. No dependency is omitted or
accepted input repinned. Only the necessary delta needs re-review after repairs.

262 affected tests pass on the working implementation; frozen source validation,
ordinary publication and actual read-only GitHub target observations follow.
Privileged activation, fixedPG execution and credentials remain disabled. No
full native suite or known namespace refusal was rerun. Application/schema/rules/
locks/PHASE_STATUS and production boundaries are unchanged. The next executable
work is source-bound validation and read-only target inventory; B2's budget decision
and independent delta/activation review precede any privileged proof.


### 2026-10-28 verified descendant publication; frozen review still pending

Published and freshly fetched material:
`d9c2670921d17f6b800d98ed935cb19e9d14e089`, tree
`0d495f0c5ebbfea0ad05a7961b5a642ce0f1d555`. Ordinary acceptance-only publication
scanned19 new objects with zero high-confidence secret/private-commit-email hits.
Main, PR24 and Mac-recovery refs are unchanged. This follow-up adds docs/evidence
only; its tree is separate and no tests are rerun merely for that metadata.

At exact clean d9c2670,990/990 diagnostics passed normally and990/990 separately
with scrubbed -I -S; same population, separate runs. Price17 and snapshot20 passed.
Related tests initially executed88:86 passed,2 errors because this fresh checkout
created the pinned browser runner0600, while the unchanged check requires0644.
Its bytes/length/hash/UID/GID matched. A disposable non-hardlinked detached checkout
of the exact same commit/tree with0644 passed88/88 and was removed. Existing checkout
permissions were not broadened; the assertion and accepted hash were not changed.
The failed run remains evidence, not overwritten. Startup10/10 passed; inert CLI78;
discovery2554/131 with zero floor/registration errors is not execution. No full
native suite or known unsupported host operation was repeated.

`docs/review/2026-10-27-runtime-control-lifecycle/oct28-descendant-evidence.json`
indexes raw results, both baseline defect reproductions, exact commands and
publication. Internal read-only inspection caught a source-mismatch fallback and
Codex fixed it with a causal regression; this is not independent Claude review.
The temporary checkout and ordinary test resources were cleaned. No account,
service, database, browser, native PG or privileged namespace resource was created.

Claude remains frozen on tested d863bc7d/tree31336c2 plus evidence03035fff/tree44177adc.
The new d9c2670 material is a separately recorded descendant pending delta review,
not a replacement target. Six historical closures remain at5e62c8e3 only; three
original gates and N1–N4 review dispositions are unchanged. Privileged activation
and credentials remain disabled. The obsolete workflow user-service body remains
unreachable after78; it cannot be activated as the fixed PG path. Exact replacement
wiring must be reviewed before live use. After applicable implementation/wiring
review passes, the bounded credential-free proof is already owner-authorized;
there is no second routine approval stop. No callable Claude channel or automatic
resumption is claimed. Full runtime/control/cleanup, sentinel/release and canonical
browser/BackupV2/APPLY/DRAFT/restart/restore remain NOT_RUN/NON-GREEN. Railway and
real purchasing readiness remain separate and unproven.



### 2026-10-28 frozen Claude target preserved; independent diagnostic repairs

Owner explicitly froze Claude's tested implementation at
`d863bc7d52cdcb34bbe0a532ddd0235cfa40e3ea` (tree
`31336c2aa583e6f68b3589c4dfe54578b3b956f3`) and its review/evidence checkpoint at
`03035fff71d63adab5b36e6f775db3932edae1e7` (tree
`44177adcde660cc0b8d194df7b0934eb109a952a`). The supplied report covers5e62c8e3
only; six historical closures remain there. Review of the frozen delta is
REVIEW_PENDING. This descendant does not replace that target or inherit approval.

A fresh Cloud checkout initially held main on a local work branch. Codex fetched
and switched to the exact clean acceptance publication without resetting or
rewriting history. The previous reusable environment was not restored here;
locked Python dependencies were installed in a disposable task-local venv with
`uv sync --frozen --python /usr/bin/python3.13`. No dependency identities changed.
Repository future commits use the already-confirmed public noreply address;
no author/committer email environment override is present. No renewed identity
verification or metadata rewrite was performed.

Two independent defects reproduced against03035fff without live privilege:
precise namespace errno/context was discarded by outer failure/cleanup, and the
workflow ran its generic real PID1 step before the inert review gate. This
source descendant preserves bounded source-bound public observations through
cleanup exception causes and lifecycle output, while excluding arbitrary nested
fields/exception text. Missing evidence stays unavailable; no generation, drain
or execution PASS is invented. Lifecycle fallback rejects other-source evidence.
The unconditional78 gate now precedes the real PID1 step. The obsolete user-service
body remains unreachable and is not the fixed PG activation path; actual workflow
activation still requires exact implementation/wiring review and a reviewed delta.

142 focused tests passed after both repairs. Two expected baseline regressions
were retained as failed evidence; the source baseline's65 focused tests passed.
Internal read-only Codex inspection is not Claude review. Frozen source-bound
broader validation and publication will be recorded separately. Registered floors
increase by13; no floor is lowered. No application/schema/rules/lockfile or canonical
phase milestone changes. Privileged activation and credential release stay disabled.
Native PG, same-generation resources/cleanup, sentinel, browser/BackupV2/APPLY/DRAFT/
packet/restart/restore and full supported suite remain NOT_RUN. Railway/commercial
readiness is unchanged. Next external gate remains Claude's frozen target; this
new material requires separate delta review before any use in live activation.



### 2026-10-27 published fixed PostgreSQL candidate — independent review gate

Latest tested material and remotely verified publication:
`d863bc7d52cdcb34bbe0a532ddd0235cfa40e3ea`, tree
`31336c2aa583e6f68b3589c4dfe54578b3b956f3`. Ordinary acceptance-only publication scanned48
new objects with zero private-metadata/high-confidence secret hits. Fresh fetch
matched commit/tree and main/PR24/Mac-recovery refs stayed unchanged. Worktree was
clean throughout the source-bound validation. Earlier306b5eed tests remain
attributed to that source; the final source-enumeration bound repair is d863bc7.

977/977 diagnostics passed normally and977/977 separately under scrubbed -I -S
(two executions of one population). Separate17 price,20 snapshot,88 related and
10 startup passed;18 imports passed; inert activation78. Discovery2541/131 is not
execution. Full supported authoritative suite and actual native PG/namespace/
cgroup/systemd/browser/recovery gates remain NOT_RUN. No unchanged native-Cloud
pg_dump or GitHub generic namespace refusal was repeated.

`docs/review/2026-10-27-runtime-control-lifecycle/oct27-postgres-version-evidence.json`
contains exact logs, hashes, failed-run attribution and publication. This follow-up
is documentation/evidence only and has a different tree; tests are not claimed
executed again. The executable fixed diagnostic and N1/N2 repairs are implemented;
N3 is an owner trust decision and N4 a corrected comment. The ledger preserves
six Claude VERIFIED_CLOSED dispositions at5e62c8e3 only, three OPEN original
findings, and new-delta review pending. CLI2.1.310/session_01JyrJEUAi36GJ6AfNcmBBxV/
claude-opus-5-5/medium attribution is owner supplied. No callable Claude channel
exists here and no new external review has been received.

Exact next gate: read-only Claude re-review of this published implementation plus
evidence follow-up, its delta since5e62c8e3 and exact dormant
`postgres_version_activation_entry`/native flag/lifecycle wiring. Upon approval,
use the already-authorized ephemeral GitHub host for one bounded credential-free
prerequisite and fixed-version proof. No second routine owner approval is needed.
If the exact namespace syscall refuses, retain actual errno and policy context;
AppArmor cause remains unconfirmed without attributable evidence, and no identical
retry/fallback is authorized. Privileged activation and credentials stay disabled
until the applicable review/machine gates pass. Actual current-generation actor,
child/aggregate resource and cleanup proof cannot be supplied by local unit tests.
Accepted browser artifacts, real PG closure fit/core policy, worker exclusion and
external cleanup remain separate blockers. This is not integrated acceptance or
commercial/Railway readiness. No automatic future-task resumption is promised.


### 2026-10-27 fixed native execution and provisioning remediation — candidate

Resumed clean publisheda05c0671f7a4e4a86a62550c4e91e8dd3cc56ff3/tree
6202c915e7a5a696699a0ac9f48046e8536ab376. The new material implements N1/N2
pre-account filesystem/IPC/source staging checks, records the narrow N3 trust
decision and repairs N4's comment without changing the two-stage chain. Fixed
sealed PostgreSQL --version now has G/I projection/enrollment and I/W stop/ACK/
FD-exec/output/cleanup wiring, linked to existing same-generation cgroup and
external observers. Actual native execution remains NOT_RUN pending new review.

Owner-supplied Claude re-review closes six original topics at5e62c8e3/tree6271745
only. `external-review-update.json` records CLI2.1.310/session_01JyrJEUAi36GJ6AfNcmBBxV/
claude-opus-5-5/medium and execution limitations. Three original findings remain
OPEN; descendant changes and N1–N4 remain pending new independent review. No
callable Claude tool or new review result is claimed. Privileged CLI stays78;
credentials stay WITHHELD. Root administration is trusted only within the owner's
explicit ephemeral diagnostic boundary; worker/runtime guarantees stay separate.

Internal causal checks caught and repaired cgroup-scan omission, wrong staging
capacity filesystem, external Git alternates, read-only/inode-exhausted /run,
private PID1 mount-ID rebinding, early failure-code loss and exception cleanup.
Raw first failures are retained, including an outdated lifecycle test fixture
that needed to supply the newly required successful pre-account checks. Tests
use synthetic files/pipes and ordinary children; no namespace/account/service/PG
live proof is inferred. Exact frozen validation/publication follows this candidate.

Review focus and dormant exact activation are in
`docs/review/2026-10-27-runtime-control-lifecycle/README.md`; the existing ledger
retains historical closure and new change-impact. Next gate is Claude review of
the new published material/activation delta, then one supported-host credential-free
prerequisite and same-generation fixed-version proof. If the precise syscall fails,
retain its actual errno/context and do not repeat that unchanged host restriction.
Runtime fit/core policy, worker exclusion and external cleanup remain independent
NOT_PROVEN gates; browser/BackupV2/APPLY/DRAFT/restart/restore and full supported
suite remain NOT_RUN. No phase milestone or commercial/Railway readiness changed.
Application source/schema/rules/manifests/lockfiles and protected refs are untouched.


### 2026-10-27 frozen source-bound validation and continuation

Latest tested material and verified publication:
`d1b8124b309bd1a436a8da3f6044faa40383c80f`, tree
`6f6a2367dea73d9bbc731876448e4b0e3a9258b2`.
903/903 diagnostics passed normally and903/903 separately under scrubbed -I -S;
these are two executions of the same population. Separate17/17 price,20/20 snapshot,
88/88 related and10/10 startup passed;18 basic imports passed, inert activation78.
Discovery2467/128 is not execution. The complete supported authoritative suite,
privileged bootstrap, new real readback cases and native PG/browser/recovery runs
remain NOT_RUN. No unchanged native-Cloud pg_dump or host namespace refusal was
repeated. Ordinary acceptance-only publication scanned28 new objects without
private-metadata/high-confidence secret hits, freshly fetched exact commit/tree
and preserved main/recovery/PR24. All code, schema/rules and lockfile exclusions
remain as stated below; worktree was clean for validation and publication.

`docs/review/2026-10-27-runtime-control-lifecycle/oct27-source-bound-evidence.json`
indexes exact raw output, counts and executed validation command source. This
follow-up changes documentation/evidence only; its Git tree must be reported
separately from the tested material. Tests were not rerun merely to change docs.
The unchanged earlier Claude target remains5e62c8e3; the combined material delta
is nowd1b8124. Original actual REQUEST CHANGES review remains attributed only to
3c1ae555/owner-reported CLI2.1.310/session_01JyrJEUAi36GJ6AfNcmBBxV/modelclaude-opus-5-5.
No Claude channel was invoked or findings received. Six dispositions pending,
three OPEN, none VERIFIED_CLOSED. Native activation and credentials stay disabled.

Authorized implementation remains. Exact next code action: connect the new fixed
image lease to the private PID1/worker --version path, with retained pidfd/start,
ARMED/block, parent SIGSTOP and actual stopped readback, exact source/generation/
role/image EXEC ACK before resume, fixed FD-based exec and bounded output/exit/FD
cleanup. Reuse the current phase/source/identity/image primitives and unchanged
I+W pids2/256MiB and enclosing512MiB/64 budgets. Then continue reviewed supported-host
live containment and external resource proof; do not infer it from component tests.
Actual native closure fit, core_pattern visibility/lifetime and accepted original
browser artifacts remain unproved. No accepted runtime is repinned or limit raised.
Railway and commercial readiness remain separate NOT_PROVEN/NOT_READY; the existing
business-readiness evidence list is unchanged. This is neither definition A nor a
claim that all independent authorized work is finished. No automatic resumption
is promised; resume from subsequently verified descendants, never reset here.


### 2026-10-27 fixed native version-image ownership — continuing

Published `ad3297ba9c81aefcc80306cdc910322bba98d439`, tree
`93abdcb1167ea4af2d55bc21352167de33b9fa7e`, passed868 diagnostics normally and
separately under scrubbed -I -S,17 price,20 snapshot,88 related,10 startup,
18 imports and inert78. Ordinary acceptance-branch-only publication scanned31
objects without private-metadata/high-confidence secret hits; fresh fetch verified
commit/tree and protected refs unchanged. That exact evidence is in the review packet.

The next descendant adds a non-authorizing fixed PostgreSQL image lease. Actual
projected private PID1 mints a fixed-role source/generation/root/image/loader spec;
the reduced U2 worker checks exact type/ownership, current credentials/filter,
parent start/death binding and its own namespace tuple before opening any image.
It accepts no caller-selected executable, argv or environment. Source registration
includes the new module so the sealed supervisor carries its exact current bytes.

The image/loader require regular555 single-link files, exact ownership, hash,
metadata, root device/mount, noninheritable readonly handles and unchanged named
identity. Exact FIFO/stdio/image descriptors are read back. The executable FD is
retained; the loader is reopened, checked and closed on each verification. Root,
body and loader failures close owned handles while preserving the original cause;
foreign replacements remain untouched, cleanup failure stays terminal, and pending
cancellation closes an unreturned image. No fork, signal, ACK, exec or credentials
are provided by this component.

Internal review identified the reduced worker's invalid upward namespace read:
U2 cannot ptrace nondumpable I in ancestor U1. The child now compares its own
namespaces to the immutable tuple actually minted by I; fresh I/G observations
remain obligations of the trusted stopped-child protocol. It still checks parent
start and PDEATHSIG. A separate no-op-verifier bypass is rejected by exact type.
These are writer repairs pending external review, not closed containment findings.

35 new image tests and228 related tests passed263/263. They use simulated namespace,
identity/root gates and real disposable file/descriptor checks; no native PG or
namespace was executed. Initial test import failed on two continuation syntax
errors; the raw failed and repaired logs remain. Discovery2467/128, diagnostics903;
no floor lowered. Application source, schema/rules and dependency lockfiles remain
unchanged from8842a9b7. Full supported-host validation remains NOT_RUN.

Next implementation: connect this owned image to the fixed --version worker and
trusted PID1 parent, retained pidfd/start identity, ARMED/block → parent SIGSTOP →
real stopped readback → exact generation/role/start/image EXEC ACK → resume and
fixed FD-based exec, with bounded output and ownership-bound cleanup. The current
lease intentionally grants none of those transitions. I+W must preserve pids2,
child256MiB and aggregate512MiB/64. Actual phase size, PG runtime execution, worker
control exclusion and complete external cleanup remain unproven. Do not infer
core safety from RLIMIT alone; host core_pattern visibility/lifetime is separate.
Privileged activation and credential release remain disabled. Claude re-review
has not been invoked/received; six findings pending, three OPEN, zero closed.
Canonical browser/BackupV2/APPLY/DRAFT/packet/restart/restore remains NOT_RUN.


### 2026-10-27 combined PostgreSQL phase closure — continuing

Published `cf63f9d2fad660aa9cda1d16217dad3040e35231`, tree
`a4d31e0c01dc67b54ac172bfa2fa8798d0034ef1`, passed839 diagnostic tests normally
and separately under scrubbed -I -S,17 price,20 snapshot,88 related,10 startup,
18 imports and inert78. Ordinary branch-only publication scanned29 new objects
without private-metadata/high-confidence secret hits; fresh fetch verified exact
commit/tree and protected refs unchanged. Both new real nondumpable readback cases
remain NOT_RUN; the116 focused simulations did not execute them.

The next descendant composes the existing sealed Python/stdlib/TCB capture and
fixed native PostgreSQL capture into a distinct POSTGRES_PHASE_POLICY. It preserves
the same generation/source/tree, rejects conflicting bytes/mode/provenance and
source/native overlaps, regenerates one identity/parent tree and preserves both
input bundle hashes. Python remains the coordinator executable; PG roles remain
separate metadata. The existing80MiB/3000-entry bounds are unchanged. Both inputs
and any unreturned output close on body, cleanup or pending-cancellation failure.
Internal review found/repaired allocation-dependent ownership registration and a
reused diagnostic post-seal constructor leak; a real memfd failure test covers it.

Dedicated phase receive/projection/consumer/report APIs reuse the existing sealed
root and actual inode/hash/maps checks. Existing diagnostic, application and PG-only
entrypoints reject the new policy. The actual guardian must still supply private
mount/parent/generation bindings before projection; local no-child checks alone
are not ownership or activation authority. The coordinator proof explicitly keeps
native PostgreSQL execution NOT_PROVEN. Internal review also identified libc locale
mappings introduced by PG's captured locale data. Only the exact fixed C.utf8 list
may be non-ELF, with captured inode/device/hash and444/r--p checks on every mapping;
ELF and locale counts stay separate. Existing diagnostic/app map rules are unchanged.

176 focused tests passed. The initial59 run had one failing test's overly broad
close-call count (it counted the sealer's internal descriptor too); repaired evidence
checks the exact allocated result FD is closed and both borrowed inputs survive.
Raw failed and repaired results are retained. Discovery2432/127, diagnostic868;
all floors increase. No actual PG capture, phase projection, native binary, host
privilege, account/service, database or credentials were used. Actual target fit
under80MiB and whole-service peak remain NOT_PROVEN; do not trim dependencies or
increase limits if the combined native target refuses.

Next executable implementation: the owned, fixed PG --version child path beneath
this projected phase init, with sealed role/image identity after U2 drop, retained
pidfd/start and parent-death binding, ARMED → actual parent stop → exact EXEC ACK
before resume, fixed env/argv, bounded output and owned exit/FD cleanup. Keep I+W
inside existing pids2 and256MiB, enclosing512MiB/64; a postmaster is a later phase.
Actual delegated worker exclusion, external lifecycle and accepted browser closure
remain OPEN. Six other findings remain pending actual Claude review; none closed
by Codex. Privileged activation and credential release stay disabled. Full supported
suite and browser/BackupV2/APPLY/DRAFT/restart/restore remain NOT_RUN/NON-GREEN.


### 2026-10-27 actual stopped-namespace readback regression — continuing

Published `c928fa3a1c3710ad8957e5e499c44e7d42d71879`, tree
`926523ed008142bebb7e88dc22d95a5bede2b977`, passed818 diagnostic tests normally
and separately under scrubbed -I -S,17 price,20 snapshot,88 related,10 startup,
18 imports and inert activation78. Ordinary branch-only publication scanned46
objects without private-metadata/high-confidence secret hits, freshly verified
commit/tree and unchanged protected refs. Exact frozen evidence is in the review packet.

The next descendant shares the actual S-side stopped-init pidfd/process/namespace
readback between CgroupLease enrollment and two explicit real CLONE_NEWPID driver
cases. The positive reexecs G in U1 before forking nondumpable I; the causal
fork-only negative retains its U0 memory namespace and must fail specifically at
namespace inspection before simulated migration. S must read back zero host
capabilities, empty groups and NNP; the driver binds a clean detached source before
and after cases. Neither case writes a cgroup, executes private-proc payload,
releases credentials or proves runtime closure. Unsupported prerequisites are
NOT_RUN, unrelated child errors and incomplete/malformed results are FAIL.

Zero host CapEff alone does not demonstrate that S cannot inspect its child U1:
Linux grants its parent-namespace owner authority in U1, and the existing reexec
repair changes G/I memory-namespace ownership. Preserve actual kernel readback;
no guardian-dictionary or FD-transfer substitute was added. Internal review caught
premature dumpability hardening before the negative's self-map writes. The early
step now binds only parent/death; nondumpability follows mapping, before I exists.
A causal order test covers this repair.116 driver/cgroup/enrollment/workflow/runner
tests pass; these simulations do not execute the two new namespace cases.
Discovery2403/127, floor2403, diagnostic839; no test removed or floor lowered.
Current Cloud's unchanged capability limitations were not reprobed.

The exact next supported credential-free component command is
`python3.13 -I -S -B procurement/tools/hosted_synthetic_pid1_regression.py --run-nondumpable-readback`
inside the reviewed dedicated zero-capability/empty-groups/NNP supervisor and clean
source-bound detached checkout. It is not wired to privileged activation. That
activation and credential release remain disabled pending applicable actual
Claude review. Six findings remain REPAIRED_PENDING_REVIEW, three OPEN, zero
VERIFIED_CLOSED; no Claude re-review was invoked or received. Full supported-host
suite and integrated browser/BackupV2/APPLY/DRAFT/restart/restore remain NOT_RUN.
Continue independent native phase projection, stopped-child binding, fixed PG
configuration and external lifetime/cleanup implementation. Accepted browser
artifacts remain unavailable; no repin or resource expansion is authorized.

### 2026-10-27 nonzero PostgreSQL worker identity — continuing

Published `5c88122508352c7e31232af2f9ffba40e064bc29`, tree
`90e4dbde43e03044e0ec88aeaaaaccc3c7d24a4d`, passed766 diagnostic tests normally
and separately under scrubbed -I -S,17 price,20 snapshot,88 related,10 startup and
18 imports. Activation exit78. Discovery2330/125 is not execution. Ordinary
branch-only publication scanned52 objects with zero private-metadata/high-confidence
secret hits; fresh fetch verified exact identities and protected refs unchanged.
The prior d90b55386/88 failed global-floor checks remain attributed to that commit.

The new dormant identity primitive maps only the same dedicated kernel UID/GID into
a nested user namespace as1000, permitting future native PostgreSQL server entry
without changing the UID0 diagnostic contract or provisioning another host account.
It requires full scoped U1 capabilities (including SETFCAP), a nondumpable U1 reexec,
private PID1 parent, empty groups, sealed root and exact protocol/stdio handles
before unshare. Exact self maps, four-field IDs, parent pidfd/death signal and
unchanged pid/net/mount/cgroup namespaces/root are read back. The existing complete
capability erasure and fixed seccomp policy are reused; current/ambient/bounding
capabilities are zero, NNP1 and securebits locked. Temporary descriptors close on
failure; partial namespace transitions require owned child termination, not rollback.

Thirty-six simulated identity tests and16 core-policy tests plus219 related tests
passed271/271. The core group includes one real disposable-child RLIMIT-only
check; it does not execute a crashing payload, handler or native PostgreSQL.
Internal review caught the /proc/<pid> directory ownership exemption; the reexec
prerequisite now checks regular uid_map ownership while nondumpable. Directional
pipe/null stdio excludes regular control files and protocol-channel aliases, and
identities are rechecked after dropping authority. These are component tests, not
actual nested-userns execution or containment. Discovery2382/127; diagnostic818;
all test floors increased, none lowered. No new namespace/server/DB or privileged
execution was performed by this continuation. Same kernel UID is deliberately
unchanged: same-UID/control exclusion and writable PG resource access remain OPEN.
Native exec recomputes dumpability; the pre-exec zero value must not be presented
as post-exec native evidence. Diagnostic sentinel checks remain unchanged.

Native exec can reset dumpability. A new phase prerequisite pairs actual
non-piped core_pattern observation with inherited hard/soft RLIMIT_CORE0, repeated
readback and zero-capability/NNP/seccomp entry. Piped/unknown policy refuses; no
sysctl is changed. The descriptor reader uses the existing cancellation envelope.
One bounded read-only Cloud check found /proc/sys/kernel/core_pattern unavailable
(ENOENT). This host prerequisite is NOT_PROVEN, not inferred from the limit-only
test. No repeated probe or kernel workaround was attempted. Two pattern reads do
not freeze host policy; external lifetime observation and sibling-memory exclusion
remain separate live requirements. Original diagnostic dumpable0 stays enforced.

Continue owned phase/runtime/native-exec and stopped-child bindings, exact PG
profile/configuration enforcement, distinct worker/private-proc isolation and
external descendant/resource cleanup. Accepted browser closure artifacts remain
unavailable; do not repin. Full supported-host suite, credential release and actual
browser/BackupV2/APPLY/DRAFT/restart/restore remain NOT_RUN/NON-GREEN. Original
Claude REQUEST CHANGES applies only to3c1ae555; six findings remain pending review,
three OPEN. No independent Claude re-review has been received or invoked here.
Saved cloud draft revision16 was read back at5c881225 with unchanged Install,
network and empty secrets. Review/Save and Publish are required to activate it;
this is not a published snapshot or tested fresh-task restoration.


### 2026-10-27 separate native PostgreSQL closure — continuing

Published `e0d4e34cb14ad6b32396bb4a167fa76459c1fb5f`, tree
`fbe45f7a7ab38ce4e881a912d5e0092068a3ed73`, passed728 diagnostic tests normally
and separately under scrubbed -I -S,17 price,20 runtime-snapshot,88 related,
10 startup and18 imports. Activation exit78. Discovery2292/124 is not execution.
Ordinary branch-only publication scanned31 objects without private-metadata or
high-confidence secret hits; fresh fetch verified exact identities and protected
refs unchanged. Prior executed evidence remains attached to that exact commit.

A separate native PostgreSQL bundle now captures the fixed root-trusted PG16
programs, initdb shell and locale program, recursive ELF loaders/libraries, native
modules, initdb SQL/config samples, exact extension controls/scripts, stopwords,
Default-referenced timezone files, bounded C.utf8 categories and synthetic NSS/
OpenSSL policy bytes. The existing80MiB/3000-entry limits remain unchanged. Native
and generated policy provenance are distinct. Lazy dependency reads enforce the
regular-byte bound before reading queued inputs. Before/after complete source
binding and sealed identity bind the current source and actual captured bytes.
The new policy is rejected by diagnostic dispatch and CPython consumer-proof paths.
It grants no native execution or credential authority.

Initial frozen d90b553 passed766 diagnostics in each interpreter and17 price/20
snapshot tests, but the broader88 group had86 passes/two failures: stale explicit
global assertions still expected2292. Both assertions now increase to2330; failed
raw evidence remains retained. No floor is lowered.

Thirty-eight new tests plus109 runtime/source/workflow/registration regressions
passed147/147. The first27-test run had two failing timezone-offset subtests;
malformed offsets had been accepted as zone names. That defect, missing locale
program, eager loading, constructor/receive descriptor ownership and cancellation
cleanup precedence are repaired with causal tests. Internal Codex read-only reviews
are not Claude approval. Discovery2330/125, floors2330, diagnostics766; no tests
removed. Actual trusted native capture/projected execution remains NOT_RUN.

Next executable implementation: bind this bundle to the owned stopped native
process/phase, enforce the exact environment and effective PostgreSQL configuration,
provide nonzero namespace identity and bounded writable resources, and verify actual
projected versions/maps. Do not infer this from BKI/path names or sealed capture.
Current Backup V2/transfer child environment reconstruction drops new supervisor
PG/OpenSSL overrides; the real child-exec adapter must enforce them. initdb needs
real controlled /dev/null; no regular-file substitute is provided. Writable auto
config, JIT/SSL/GSS/preload controls, dynamic shared memory, complete descendant
cleanup and whole-service accounting remain phase obligations. No PG process,
service/account, privilege, credential or browser action occurred. Full supported
suite and integrated acceptance remain NOT_RUN/NON-GREEN; six findings pending
review, three OPEN. Existing source/schema/rules/lockfiles remain unchanged.


### 2026-10-27 populated runtime snapshot binding — continuing

Published `3ce642690bd9433b1924752bb6044ca1fb22d5ff`, tree
`6b1004838bce08385c4389118c4c791172a08e7a`, passed728 diagnostic tests normally
and separately under scrubbed -I -S,17 price tests,88 related,10 startup and18 imports.
Activation exit78. Discovery2272/123 is not execution. Ordinary branch-only push
scanned38 new objects without private-metadata/high-confidence secret hits; fresh
fetch verified commit/tree and protected refs unchanged.

The new adapter requires a caller-owned fresh local runtime connection, checks
actual libpq hostaddr before SQL, starts read-only repeatable-read and imports the
retained provisioner snapshot before any SELECT. It uses existing runtime
attestation once, binds the distinct runtime/backup-release identities, reads the
actual V2 state-facts API and storage bindings, proves complete captured table and
sequence coverage and exact summary/hash correspondence, then ROLLBACK plus idle
readback before returning immutable evidence. Failed/ambiguous rollback withholds
results and preserves the original failure. It opens no connection or process.
Twenty focused tests and105 related tests passed; first18 setup errors and repairs
are retained. Internal review found/repaired host-versus-hostaddr and inet-text
netmask producer mismatches. No actual SQL/DB/server execution occurred. Snapshot
labels cannot prove stopped writers, physical cluster ownership or non-MVCC sequence
quiescence. Discovery2292/124;728 diagnostics,17 price and20 snapshot tests remain
separate registered populations; supported-host full suite remains NOT_RUN.

Continue native PG16 closure and foreground process leases, fixed full/schema
capture, and fenced final-role/catalog reconstruction. Native initdb invokes a
shell and PostgreSQL children; runtime includes those ELFs, explicit modules and
initdb/timezone data, not only pg_dump. PG refuses namespace-visible UID0; compose
a separate nonzero phase identity while preserving the diagnostic worker/profile.
Cloud lacks trusted /usr/lib/postgresql/16; agent-owned extracted binaries are not
positive trust evidence. Do not repeat the known native full-suite refusal.
The larger historical acceptance ceiling does not authorize raising the current
diagnostic512MiB/64-task envelope. Task4/7 composition remains authorized coding;
review, applicable resource contracts and same-generation live gates still hold.

Accepted Node/Chromium artifacts remain unavailable locally. Read-only public
research found a Node24.13.0 recipe candidate, but no original derivation/signed-NAR
link to accepted9cyx output or f360 executable digest. Cache CONNECT403 is a proxy
failure, not evidence the origin lacks artifacts. Chromium's original recursive
content provenance remains unresolved. No repin, workaround route, install, remote
private-data access or privileged activation occurred. No Claude re-review received.


### 2026-10-27 immutable recovery inputs and owned storage — continuing

Published `427dd1b28e287a3e9183c9db736407dcf5dabfb5`, tree
`32ac24c47a1c78131b6240c622221c176fde991c`, passed685 diagnostic tests normally
and separately under scrubbed -I -S,17 application price tests,88 related,10 startup
and18 imports. Activation exit78. Discovery2229/121 is not execution. Ordinary
branch-only publication scanned41 objects without private-metadata/high-confidence
secret hits; fresh-fetch identities verified and protected refs unchanged.

The next component seals exact private dump/schema/storage bytes into owned memfds,
binds a sealed use-list without asserting native TOC emission, validates the actual
writer's bounded PAX storage archive against exact content-addressed database
bindings, and materializes one fresh nonce tree through retained directory handles.
Every creation, short write and removal checks the retained ancestor/private-parent
boundary. Unknown/replaced/ambiguous resources prevent path cleanup; identity-safe
FDs still close and original failure remains. No recursive removal or chown occurs.
Forty-three component tests and75 TOC/registration/workflow regressions passed.
Initial errors/noncausal fixture failure are retained, with repairs. Read-only
internal review found/repaired UUID-policy, FD-registration and pre-effect chain
gaps. Same-UID races, external handles and fatal-signal/manager-kill cleanup remain
external live obligations; catchable SIGINT evidence does not prove those paths.
Discovery2272/123, diagnostic population728; full supported-host suite NOT_RUN.

Authority correction: October10 approved design6/plan4/7/8 already authorize the
separate browser/PG runtime, process and isolated network composition, populated
recovery and phase-specific resource limits. Earlier wording that diagnostic
pids.max2/512MiB required a new owner decision before all such coding was too broad.
Continue that approved implementation without repinning inputs, increasing approved
phase limits or weakening containment. Privileged/live/credential gates remain
closed pending applicable independent review and machine proof. Next: populated
runtime snapshot adapter, native capture/target reconstruction/fencing and phase
composition. The state-facts helper requires the runtime connection, separately
importing the provisioner-exported snapshot; its runtime and backup-release hashes
are distinct. Source-stop/sequence quiescence and physical cluster identities must
remain explicit gates. No DB/service/browser or privileged action ran here.


### 2026-10-27 populated recovery catalog/TOC — continuing

Published `79cdda40042bfece3fbb4204c97fefce4c1c5384`, tree
`dbe42b5b5ca0a0787daa4932860eed83a443f8ee`, passed661 diagnostic tests normally
and separately under scrubbed -I -S,17 application-dependent price tests,88 related,
10 startup and18 imports. Activation exit78. Discovery2205/120 is not execution.
The ordinary branch-only push scanned36 objects with no private-metadata or
high-confidence secret hits; fresh-fetch verified; protected refs unchanged.

The new dormant recovery component reads supplemental identities only after the
existing final-catalog attestation in a retained repeatable-read/read-only snapshot.
It requires exact pgcrypto function membership/definitions/final owners, rejects
unsupported inheritance/extension/ownership shapes, and checks bounded full/schema
PG16 TOCs against actual OIDs. Required table data and every sequence SET remain.
Optional inline defaults/CHECKs use actual paired serialization, not guessed counts.
Both dumps must use the explicit no-ACL/comment profile; final fixed permissions
and mixed extension/function ownership must later be reconstructed and attested.

Twenty-four pure tests and51 related registration/workflow tests passed. Internal
read-only review found a CTE system-column omission and an extension-membership
completeness gap; repaired causal tests remain component evidence. Native SQL,
dump provenance, populated capture and restore have not run. Discovery2229/121,
diagnostic population685; no floors lowered. A discovery helper initially passed
an incorrect argument shape and was corrected; no suite was executed by discovery.

Existing pre-APPLY Backup V2 and pre017 transfer are not populated recovery APIs.
Do not replay017, replace transfer provenance, use legacy ACL normalization or
assume PUBLIC-only CONNECT revocation fences successor logins. Continue held-byte
recovery inputs and explicit capture/restore composition while preserving reviewed
host identity/network/process prerequisites. No privileged/credential/browser/DB
execution or independent Claude re-review occurred; six findings remain pending,
three OPEN. Application source, schema, rules, manifests and lockfiles are unchanged.


### 2026-10-27 selected-offer and price packet evidence — continuing

Published `4d54fb5ce222df8dd200843b4b5450ac396cc37d`, tree
`5e380524faabb6f1de6962e78907e34f3d612c76`, passed658 diagnostic tests normally
and separately under scrubbed -I -S,88 related,10 startup and18 imports; activation
exit78. Discovery2185/119 is not execution. Ordinary branch-only publication
scanned34 new objects with no private-metadata/high-confidence secret hits and
fresh-fetch verified. Protected references were unchanged.

The next component uses the actual selected-manifest classifier and final-tier
predicates, binds retained intent/APPLY/mapping/preparation bytes and five observed
selections, and validates all seven mapping outcomes. It pins the registered
Southern policy/CSV/source rows, compares six consumed frozen-price rows, initial
tiers and recommendation costs, and uses the actual strategic evaluator. Western
legacy tiers require exact ladder matches. Full-vendor scope, random apply-event
UUID and database snapshot authenticity still require connected observations.

Internal review exposed real producer mismatches: mapping offer IDs are strings;
PostgreSQL NUMERIC mapping metadata becomes JSON floats; initial-cost projections
and proof/outcome linkage were incomplete. Repairs keep finite positive bounded
NUMERIC(12,4) support only at explicit mapping pack paths in three packet members.
Default JSON, money, IDs, forecasts and other fields continue refusing floats.
Actual parser/classifier fixtures preserve source shapes without claiming database
lineage authenticity. The first fixture run had12 serialization errors; repaired
43 tests passed. Internal static re-review found no further scoped P0/P1/P2.

Registration becomes2205/120. The existing no-site-package diagnostic population
becomes661 with three parser regressions. Seventeen new application-dependent
price tests run separately with the unchanged locked environment; they are not
silently added to or skipped by the isolated gate. Complete authoritative execution
still requires the supported reviewed host. Continue populated recovery validation
and execution components; no live privilege, credential, browser or restore action
has run. Six original findings remain pending independent review, three OPEN.

Reusable setup draft revision15 was saved and read back, including the exact4d54fb5c
checkout and updated Start instructions. Install bytes and empty secret requirements
were unchanged. Full workspace discovery distinguished the uv Git barrier and pnpm
cache alias from actual projects. Saving is not publication, a clean snapshot or
a successful fresh-task restoration; those remain unverified.

### 2026-10-27 restart state and artifact parity — continuing

Published `7ec3901e2ce6cfed957068f45a136d5057c6f7bb`, tree
`a6e48b02ac05ab426a557864a3a2349a293995de`, passed642 hosted tests normally and
separately under scrubbed -I -S,88 related,10 startup and18 imports. Activation
remained exit78. Discovery2169/118 is not execution. Ordinary branch-only push
scanned35 new objects without private-metadata/high-confidence secret hits and
fresh-fetch verified; protected references were unchanged.

The next dormant parity component consumes the existing Backup V2 state-facts
shape, bounds and strictly types its inventories, rejects duplicate relation or
sequence names, and compares every supplied hash/count/sequence value/called bit.
It checks exact canonical summary counts, source SQL aggregation ordering and
three registry-bound artifacts with identical bytes across distinct transfer GUIDs.
Its source-schema compatibility test executes only the actual dependency-free
parser; it does not simulate a database, attestation or lifecycle operation.

Sixteen tests passed; internal read-only review found no concrete defect. The
result explicitly leaves source-observation authenticity, complete catalog coverage,
restart, restore and cleanup unproven. Fresh GUIDs are not evidence a restart took
place. Registration becomes2185/119; hosted658. Existing pre-APPLY V2 remains
pre-APPLY recovery evidence and cannot restore later DRAFTs. A separate populated
staging recovery executor is authorized work, but legacy V1 and initial-transfer
restorers cannot be used unchanged. Preserve final ownership/catalog/roles and
original transfer provenance; uncertain target mutation must remain quarantined.
Continue selected-price and populated-recovery components. No live operations or
independent Claude re-review occurred; all existing activation/release gates hold.

### 2026-10-27 packet forecast and net need — continuing

Published `40c6b3111121c3238b81c82b0de66f47cd654199`, tree
`744f3f06837357a84394bc91a2d0d1781927c263`, passed620 hosted tests in both the
normal and separately scrubbed diagnostic environment,88 related,10 startup and
18 imports. Activation remained exit78. Discovery2147/117 is not execution.
Ordinary branch-only publication scanned33 objects with no private-metadata or
high-confidence secret hits, fresh-fetch verified, protected refs unchanged.

The next component calls the actual registered V2 forecast/need validators over
five frozen contexts, including the fee-blocked loose item and ALLOCATED item.
The missing selected head remains NOT_REACHED with no invented calculation.
It binds all six forecast-member projections, four observed browser forecast
hashes, canonical138 UNKNOWN daily observations, exact Buffalo evaluation instant
and vendor calendars, packs, inventory/open POs, baseline quantities and model
metrics. The Western baseline remains one case/four units, separately from the
owner's two-case/eight-unit edit. Canonical need is36/4/4/loose4/0 for the five
calculated contexts; this is recomputation evidence, not executed purchasing.

Internal read-only review found and the writer repaired NUMERIC serialization,
manifest/calendar timestamp and duplicated-model-field gaps. Twenty-two new tests
include a structurally valid rehashed divergence that the connected forecast
validator rejects. One earlier metric negative reused the actual classification
and failed; its repaired differing-class case and raw failure remain attributed.
Registration becomes2169/118; hosted642. Exact frozen tests must retain their
own material identity. Continue selected-price authority, state/artifact parity
and the populated recovery path. No live browser, restore, privilege or credential
execution occurred. Six findings remain pending external review, three OPEN.

### 2026-10-27 packet owner decisions, exclusions and readiness — continuing

Published `614071f6f4da1976201622b5b310ef13052f0444`, tree
`563820a8810efb735550933f86997eb692b31643`, passed599 hosted tests both normally
and independently under scrubbed -I -S. These are repeated executions of one
population. Related88, startup10 and imports18 passed; activation exited78.
Discovery2126/116 is not execution. Ordinary branch-only publication scanned35
objects without private-metadata/high-confidence secret hits, and fresh fetch
verified source identities; protected refs were unchanged.

The next dormant packet validator binds four owner decisions to observed
recommendation/offer identities and actual exported CSV economics, calculated
inventory/days supply, two preserved OPEN exceptions with exact RUN_ONLY owner
acknowledgements, and vendor/DRAFT/Variant readiness. It runs the actual scoped
readiness predicate over strictly typed frozen gates; WARN and unrelated scoped
FAIL retain the application's semantics. Unexpected material confirmations,
missing gates, wrong actors/scopes, changed global rules or missing final tiers
refuse. These are evidence checks, not current database readiness or PO authority.

Internal read-only review found and the writer repaired a flat-versus-nested
forecast field mismatch, unchecked rejected-item stock/incoming and Python
boolean/integer equality in nested evidence. Twenty-one tests use the actual
review CSV renderer and readiness predicate.
The result remains PACKET_REVIEW_READINESS_COMPONENT_ONLY. Forecast/need and
source-offer authority still require separate reconciliation, and registry
expectations still require an authenticated same-generation source. Continue
those components and restart/restore; no integrated or external-review PASS.
Registration becomes2147/117; focused hosted620. Frozen test results retain their
own source identities. Six findings remain pending independent review, three
OPEN. Privileged activation and credential release remain disabled.

### 2026-10-27 packet identity and economics — continuing

Published `08edc886020dcb23379df46e9ecd32cce3bbfa73`, tree
`d2952d65d99b32fac1830e610bbff66af4b98d4a`, passed all 576 hosted tests in both
normal and independently scrubbed -I -S environments. These are two executions of
the same population. Related88, startup10 and imports18 passed; activation exited78.
Discovery was 2,103 / 115 modules, not execution. Ordinary branch-only publication
scanned43 objects with zero private-metadata/high-confidence secret hits, fresh
fetch matched, and protected refs remained unchanged.

The browser review observation now retains its actual vendor-to-DRAFT UUID pairing.
The next dormant validator binds original preparation JSON bytes to the digest
consumed by review, exact source/run/principal, registered artifact identities and
observed links/sizes. Each vendor CSV must equal its own embedded packet member;
unique Variant rows, SKU, physical/qualifying packs, reviewed DRAFT identity,
fees/minimum disposition, actor, preview, capture source/date/UTC instant/location
and quantities reconcile. Its cash totals and counts derive from validated rows
and vendor economics, checked against two DRAFTs / three lines /14 members and
$282+$7=$289. Whole-manifest hashing binds the frozen context to preparation.

Internal read-only review found and the writer repaired missing frozen vendor/pack
and capture-date continuity, a noncausal duplicate-key negative and UTC-normalization
compatibility. Actual API CSV/ZIP renderers produce component fixtures; these are
not executed workflow outputs. The new module has23 tests;46 packet/review tests
passed after final repairs. Registration becomes2,126 /116; focused hosted599.
Frozen results must retain their own source identity.

The result explicitly remains PACKET_IDENTITY_ECONOMICS_COMPONENT_ONLY. It does
not establish database-registry authenticity, full forecast/need/readiness,
review-decision/exclusion evidence, restart or restore. Continue those independent
components and composition; do not mark integrated acceptance complete. Six
external findings remain pending review and three OPEN. No independent Claude
re-review or live privilege/credential/browser execution has occurred.

### 2026-10-27 bounded artifact ingress and isolated diagnostics — continuing

Published `81a89374f30f2ad980f2ed08538b522a583035ac`, tree
`b16bb7823ecf327be42aa26e5d133b9e8a3adf2b`, passed 552 hosted, 88 related,
10 startup and 18 import checks. Its ordinary branch-only push scanned 41 objects
with no private-metadata/high-confidence secret hits, then fresh fetch matched.
Discovery was 2,079 / 114 modules, separate from execution. Protected refs stayed
unchanged; no privileged bootstrap, credential, browser or production action ran.

The new artifact reader reuses held ancestor/directory descriptors, requiring a
private owned download root and exact GUID basename. It rejects links, special
files, owner/mode/size/hash drift and path replacement, reads bounded bytes once,
and retains immutable bytes tied to independent registry expectations. It never
reopens a returned path or removes resources. Internal review found an acquisition
cancellation gap; the existing resource-operation envelope and real SIGINT tests
at ancestor/leaf acquisition now prove local FD closure. Fixed diagnostics reject
malformed roots and unsupported ZIP versions without exposing payloads.

ZIP framing checks exact source-generated layout, 14 unique flat members, bounded
raw DEFLATE, CRC/length/EOF, 13 manifest entries and original-byte hashes. A 1MiB
artifact / 4MiB expanded parser cap does not raise host budgets. Tests deliberately
use framing fixtures, not workflow-produced purchase outcomes. Procurement,
forecast, registry authenticity, restore and containment are not certified here.
The new module has 23 tests; 66 affected tests passed including contract floors.
Registration is 2,103 / 115 modules; hosted focused count becomes 576.

A separate portability probe exposed FastAPI in a -I -S route-argument test and
Node outside this Cloud host's scrubbed PATH. The test now executes the actual
route arguments using stdlib only; exact header inventory prevents overrides.
Locked FastAPI/Starlette rendering was separately executed successfully for CSV
and ZIP, with source/lock/Response-file hashes. Focused diagnostic tests receive
one explicit Node path and log its version/hash; native capability, PID1 and
bootstrap environments remain unchanged. This is diagnostic tooling, never an
accepted browser-runtime identity. All failed probes are retained. A clean frozen
run will include the whole focused population under the repaired isolated env.

Continue observed vendor/draft binding, semantic packet reconciliation and the
restart/restore composition. Six external findings remain pending review, three
OPEN, zero independently closed; the live and release gates remain disabled.

### 2026-10-27 guarded download collection — continuing

Published and freshly fetched `97b462f272e296bd00d806cc026df400c4edf2c3`, tree
`382d87cb196499d964af6b0ffb0155615da66abd`, passed534 hosted,88 related,10 startup
and18 import checks at its clean source. Bootstrap exited78. Two preceding stale
registration failures and a wrongly configured ad-hoc import path are retained
separately; corrected frozen evidence is source-bound. Discovery2061/113 is not a
full execution. Ordinary branch-only publication scanned35 objects with zero
private-metadata/high-confidence secret hits; protected references were unchanged.

The next dormant component intercepts one exact artifact GET and collects browser
transfer events subscribed before clicking a revalidated anchor. It binds GUID
begin to an already-issued fresh request, including legitimate completion before
continuation/click ACK. HTTP response evidence can arrive later within the same
deadline. Exact session-reported browser context scopes cancellation. Actual API
attachment headers are executed in a source-derived regression. Bad headers,
extra/replayed transfers, wrong frame/URL/name, decreasing/invalid counts,
missing HTTP, abort, timeout and concurrent collection refuse. Unrelated GUIDs
are never cancellation targets. Unknown disk paths are never opened.

Transfer observations remain PROVISIONAL and explicitly NOT_READ/NOT_VALIDATED.
Closing JS subscriptions is not browser/process/resource cleanup. The reviewed
outer driver must own download storage, configure this same browser context and
retain the all-target/egress and lifecycle controls. The parser limit is1MiB per
artifact, not an increase in approved host budgets. Internal read-only reviews
identified source-header, temporal-generation and context gaps; writer repairs
have46 adapter/download tests passing. New module18 tests raises registered floor
to2079/114 and hosted focused552. Frozen results follow with the exact source.
Continue bounded file/packet verification and restart composition; live release
remains disabled and independent Claude re-review has not been received.

### 2026-10-27 preventive browser protocol adapter — continuing

Verified published predecessor: `d6d40ebee90881378ed222f0c9286c4f70987514`, tree
`745d0a7cefc6e7683add9213f4959a5ba60ed976`. Its frozen checks passed 506 hosted,
88 related, 10 startup and 18 imports. Bootstrap refused with exit78. Discovery
2,033 / 112 modules is separate, with zero executed by discovery. Ordinary push
and fresh remote fetch matched; protected refs were unchanged.

The new inert CDP adapter supplies the existing browser components' guarded page
interface. It does not connect, launch, login or release credentials. One socket
owns one command dispatcher; the session must identify its own target and frame.
Mutation requests are intercepted before forwarding, with one exact synchronous
allowance. Denial latches before its acknowledgment; throwing/async callbacks,
colliding IDs and ambiguous continuation fail closed. Responses and redirects
bind fresh requests, session/frame/loader and operation generation. Navigation has
bounded deadlines and causal load evidence; only the exact destroyed-context
error can be reconciled with an actually observed POST/navigation. Status reads
execute a bounded UTF8 stream in the existing page and require a fresh GET/200.
Cancellation closes pending commands/timers, while terminal denial observation
remains until target absence is proved.

Internal read-only investigation found and the writer repaired denial races,
missing command-session/target binding, stale ledgers and fabricated JSON-read
acceptance. The 28 causal tests use scripted CDP events, not Chromium. An earlier
27-test run exposed three positive-fixture CSRF-format failures; a combined run
also caught the workflow's stale expected count. Both are retained as failed
evidence. Registration now adds28 to the existing floor:2,061 /113 modules; hosted
focused floor534. Initial frozen9f90eb1 ran534 hosted PASS; related88 had86 passes and two stale
population-constant failures. Those expectations are raised to2061 without changing
test floors; the failed raw evidence remains. Repaired frozen results follow.

The eventual driver must have ONE Fetch resolution owner combining egress and
mutation policy. Attaching the old permissive Fetch handler alongside this one
is forbidden. Accepted browser/runtime/process composition remains unresolved;
this adapter cannot establish containment. Continue the dormant download collector
and bounded packet/restart components. Six findings remain pending independent
review and three OPEN; no Claude re-review or live activation occurred.

### 2026-10-27 upstream preparation component — continuing

Verified published implementation: `2bfd85fed1ec43adc68807a503bbc175a9190b0d`, tree
`a164f0b25603204e68148d84c3503912aee6cfa5`. Its clean frozen checks passed 485 hosted,
88 related, 10 startup and 18 imports; activation exited 78. Discovery was 2,012
across 111 registered modules, execution count zero. The ordinary branch-only push
was secret/private-metadata scanned, freshly fetched and matched; protected refs
were unchanged. Raw evidence is added to the existing October 27 review packet.

The new inert preparation step ports the exact unbuilt V1 retirement and canonical
V2 preparation, with three individually guarded POSTs. It checks every displayed
retirement fact, unchanged retired fingerprint and zero DRAFT/artifact prestate.
The resulting new run/recommendation/blocker IDs are observed, not preseeded, and
become the review component's binding. That proof digest includes the principal,
price batch and vendor identities passed downstream. Exactly four unique forecast
sections must retain visible synthetic-authority/limited-availability warnings,
V2 policy/schedule identities, actual vendor/calendar fields, Buffalo timezone,
138-day history, original quantities, H17/H3 windows and target arithmetic.
Conflicting aliases, missing warnings, duplicate/orphan forecasts, stale methods,
changed form fields and unexpected mutations refuse. This is observed server UI
evidence, not an independent recomputation of forecasting or live browser proof.

Twenty preparation causal tests passed before the final actual-API renderer test;
the registered module now has 21. Discovery floor becomes 2,033 / 112 modules and
the hosted focused gate 506. The next frozen record must report actual counts.
Internal static review found no remaining concrete issue in this component after
the writer repaired proof coverage, forecast inventory and calendar conflicts;
this does not substitute for Claude review. Continue the real guarded CDP adapter
and download/restart composition where independent implementation is authorized.

Reusable cloud Install/Start draft revision 14 was saved and exact contents read
back. It adds the tested local Git maintenance settings, preserves the verified
public noreply identity and lightweight startup, and records current boundaries.
Saving is not publishing a snapshot or proving a fresh-task restoration. Existing
unattributed resources remain untouched. No production or phase status changed.

### 2026-10-27 mapping, owner review and final resource evidence — continuing

Published source before this delta is `d4ca8caaa94ecef76aa0faee094e4a7a44cccd55`,
tree `4b73bd1c7adaa6f62814b2e30e97e49ff7a88ced`. Its frozen 439 hosted, 88 related,
10 startup and 18 import checks passed; discovery was 1,966 / 109 modules, not a
full-suite execution. The adjacent review packet preserves these exact logs and
all earlier failed/component evidence. Six findings remain pending independent
review, three OPEN. No Claude re-review has been received or automatically called.

This descendant implements two further inert browser components. Mapping performs
fresh intake, seven exact candidate decisions and five separate selections through
25 guarded POSTs. It binds selected decision identity to the existing UUIDv5
contract and rejects source-type coercion, other offers, stale/preseeded state,
preview drift, legacy fields, duplicate/replayed requests and altered redirects.
The owner-review component performs two RUN_ONLY exclusions, ACCEPT/EDIT/REJECT,
independent economics previews and separate vendor DRAFT confirmation. It checks
actual synthetic supplier SKUs, pack/ordered-unit conversions, applied CS2/BT18
and BASE tiers, per-vendor minima/shortfalls/fees, distinct PO UUIDs, persisted tier
continuity and captured stock. Three bounded artifact links are observed, without
claiming download, 14-member packet verification, restart or restore.

Internal static reviews found and the writer repaired actual DOM `br`/text-content
compatibility and incomplete final economic/identity assertions. The scripted
fixture now reflects source-defined Southern DOLLAR20 and Western DOLLAR120 terms
with 18 shortfall; its multipack orders eight units, not 24 qualifying bottles.
Actual API/gateway renderers are exercised for confirmation form compatibility.
The registered new modules have 20 mapping and 23 review tests. Together with three
new observer regressions, registration increases to 2,012 tests / 111 modules and
the hosted focused gate to 485. Discovery is never reported as passing execution.

The external observer now exports its final pre-stop aggregate sample rather than
the earlier service-drain snapshot. Final OOM/read failure cannot accept a cached
proof or stop an unverified slice; stale proof and aggregate mismatch refuse.
All 45 observer/lifecycle tests passed; subsequent 115 affected tests passed before
the final DRAFT assertions. Frozen descendant results follow after publication.

All components remain dormant and non-authorizing. Full runtime/browser closure,
worker/control exclusion and native full-service cleanup remain OPEN pending the
combined review and actual same-generation proof. Independent preparation,
download/restart adapter work remains; the live gate is not a blanket coding stop.
Continue that work after publishing this tested component. Actual browser-phase
process/identity/network composition still needs the precise contract decision
recorded in the review packet. No production or canonical phase milestone changed.

### 2026-10-27 staging APPLY component — independent implementation

Published lifecycle material: `4dd50dea0eb719776b166f0708e8177239780975`, tree
`3890ff1e138ff343e9c855fc4577bebf9bfd4a45`, freshly fetched after ordinary
branch-only publication. Frozen424 hosted,88 related,10 startup and18 imports
passed; discovery1951/108 is separate from execution. Both explicit kernel
component drivers passed three cases each at this source. The application
projection contained81,844,207 bytes and verified51 mapped ELF files. These
same-source component runs are distinct launches, not combined containment PASS.

The new inert staging APPLY step validates the full trusted expected intent and
public verified-BackupV2 bindings, confirmed batch, canonical preview hash, exact
five-field final form, unchanged CSRF, one-shot actual request,303 redirect and
APPLIED_CURRENT status. It takes no login/DB credentials or backup path, grants no
execution authority, and is not connected to the fixed confirmation-only worker.
The page adapter must intercept all mutations before forwarding and return to
its existing deny policy when each allowance closes. No boolean claims that the
real browser adapter exists or has passed. Source/confirmation/backup expectations
must come from the independently verified launcher evidence, never this DOM.

Fifteen tests execute the actual JavaScript transition/form programs in a scripted
DOM/request adapter. They prove fault reach, exact intermediate POST counts,
byte-preserving form submission, complete backup/prestate checks, duplicate/wrong
route/replayed POST rejection before forwarding and post-effect redirect/status
refusal. An internal reread caught and repaired stateless repeated-POST allowance,
mutable binding serialization and falsely permissive negative tests. This is
internal review and scripted component evidence, not authenticated browser APPLY.
Registered population becomes1966/109; the final frozen focused gate requires439.

Existing local multivendor DOM actions and V2 output validators already cover
selection, owner review/edit/reject, separate DRAFTs and14-member/$289 reconciliation;
reuse them after live composition is resolved. Current worker pids.max=2/exact I/W
threads, private proc, isolated NET, root-inside-U1/locked syscall policy and accepted
Nix/Node/Chromium contracts cannot directly run the existing Python→Node→external
Chromium flow. No extra tasks, host-proc exposure, --no-sandbox, pin substitution or
new privilege is authorized implicitly. Remaining composition needs its precise
security-preserving contract decision and review; privileged activation and release
remain blocked. Preparing source-bound combined re-review/evidence is next.

### 2026-10-27 dormant lifecycle fault driver — NON-GREEN

Latest verified published material: `d1c416d1afe4192f56f1369b158ea4b4533d8d65`,
tree `8f932530bb08a72859a5c543bd1fff770048ec4b`. Frozen402 hosted/88 related/
10 startup/18 imports passed; inert activation78. The repaired application kernel
component passed three cases again:81,829,520 sealed regular bytes,51 mapped ELFs,
124 current application files and680 original-wheel files. Exact remote identities
were freshly fetched after an ordinary branch-only push; protected refs unchanged.

This delta adds the missing dormant executable lifecycle driver using the same
account, launcher, observer and cleanup paths. Fixed cases are normal, actual
operator SIGINT deferred through cleanup, manager SIGKILL after verified SIGSTOP
and actual ACK, ACK EOF, ACK deadline expiry, and partial provisioning after the
acknowledged locked/no-sudo account stage. The timeout case exercises the existing
20-second namespace deadline, not systemd's separate120-second startup timeout.
No environment/CLI/caller-PASS switch activates native privilege. Every native
signal targets only the exact source/generation/invocation/retained-actor binding.
Unacknowledged/ambiguous cases retain the journal and identity; a successful
negative assertion never marks quarantine as cleanup or resource acceptance.

Internal review caught an evidence defect: terminal observer state did not prove
all descriptor closures succeeded. That success is now tracked separately and
required for drain proof; failing-close regression cannot report closure PASS.
424 hosted tests passed before freeze, including22 new lifecycle tests. Real
unprivileged pipe HOLD/DROP and deferred SIGINT components execute; privileged
commands remain simulated. Discovery floor becomes1951 across108 modules.
Actual normal/cancel/manager-kill/timeout/partial-setup host results remain NOT_RUN
pending combined Claude review and reviewed activation. Full supported suite is
still required; no unchanged native pg_dump failure or GitHub unshare failure was
repeated. Final evidence/re-review ledger follows at the frozen checkpoint.

### 2026-10-27 application kernel component and cancellation repair

Frozen `afd6ecad4c54490d99804c23f16b53913772fdc9`, tree
`39b631e1adfe6374a87ac4f2ae79f0e7c4f8c2e2`, passed401 hosted,88 related,
10 startup and18 imports. Its explicit application kernel component passed all
three cases: sealed current-application imports/native calls and two required
refusals (missing New York timezone and private wheel libpq). The projected root
contained81,828,848 bytes under the unchanged80MiB limit;51 mapped ELF files were
verified after imports. No server/lifespan/DB/browser ran. The host identity,
groups, cgroup and actual worker-entry gates were deliberately NOT_TESTED.

A further internal review found pending cancellation during signal-mask restoration
could strand the completed bundle. The ownership-aware wrapper now closes it and
the new deterministic failure test passes. Discovery floor becomes1929/107 modules;
402 hosted tests are registered. This repair and subsequent evidence need review.
The executable external lifecycle fault driver is still missing; continuing its
implementation is authorized while actual privileged activation remains disabled.

### 2026-10-27 original-wheel application closure — implementation, NON-GREEN

Verified published observer material: `b78e3ee69fcd1a841926fba5a377d7ef116d2af7`,
tree `144b97a0a7f1097fb31241f15da90f180da41f59`. Ordinary branch-only push and
fresh fetch matched; protected refs remained unchanged. Its frozen results were
365 hosted, 88 related, 10 startup and 18 imports passing; the inert gate exited78.

This delta connects the unchanged23 uv.lock wheel artifacts and current Git-bound
application inputs to the existing sealed projection/exec component. Original
archive size/SHA256 is checked before bounded ZIP parsing; complete RECORD,
METADATA, WHEEL tags, ownership, safe paths and absence of installer/startup hooks
are required. No installer, code execution or relocation authenticates an archive.
The exact wheels contain680 files/31,722,056 regular bytes. The narrow ELF resolver
preserves original bytes and transitive private DT_RPATH; RUNPATH, missing private
libraries and foreign ownership refuse. Root-trusted Buffalo/UTC timezone bytes
are included separately. Frozen OCI/Nix pins and application/lockfiles are unchanged.

401 hosted tests passed before freeze, including36 new causal tests. An earlier
167-test run had166 passes and one stale workflow count assertion; the explicit
count was updated without lowering floors. Registered population is1928 across107
modules, preserving1828. Internal read-only review found and writer repaired an
application mutable-HEAD race, completed-bundle cleanup leak and private-library
parent mismatch. These are internal checks, not independent Claude closure.
The explicit application kernel component remains pending at this freeze: private
network, projected imports/native calls/timezones and missing-dependency negatives;
no lifespan, service, database, browser or credential execution. Next run the frozen
component, repair demonstrated failures, then publish source-bound evidence.

Application import closure is not application/browser acceptance. Privileged
activation and release remain disabled; the fixed worker identity/seccomp contract
and accepted Chromium sandbox/runtime requirements still need reconciliation.
No browser --no-sandbox fallback, new runtime pin or resource-limit increase is
permitted. Six original findings remain pending review, three OPEN. Claude's frozen
5e62c8e3 target remains unchanged; the remaining descendant delta requires review.


### 2026-10-27 external observer and fixture cleanup — implementation, NON-GREEN

Latest verified published material: `aa5fe65b30c9b6ac8aabd71d7d216d04f45aa733`,
tree `a81d357ac9084ed80c9c5d6b82000a361e812462`. Ordinary branch-only publication
and fresh fetch matched; main/PR24/recovery refs were unchanged. Its frozen
hosted335, related88, startup10 and imports18 passed. Three explicit real kernel
projection/exec cases passed from a clean detached clone: projected execution,
missing projected interpreter, and missing projected libc despite host copies.
These are credential-free component results, not conforming host/worker entry,
application runtime sealing or browser acceptance. An earlier related run at
ac12215 had86/88 passes and two obsolete global-count assertions; those were
repaired. A worktree source-layout refusal and a concurrent source-path-change
refusal were retained; the serial complete-clone check passed without weakening
source validation.

This continuation implements an outside observer and durable private quarantine.
Its fixed native plan adds one nonce-owned accounting slice at the same aggregate
512MiB/64-task limits, with the exact existing service inside it. Existing ancestor
controllers/permissions/limits remain unchanged. This new parent, busctl invocation,
service path and pipe ACK wiring require the combined independent review; all live
activation remains unconditionally disabled. A service-internal observer cannot
cover manager kill; retained counters alone can become unreadable after removal.
The outside observer holds read-only controls and exact process/object identities,
acknowledges the live generation before CLOSE, samples final aggregate resources
while its parent still exists, and only then removes that bound empty envelope.
Unknown descendants, lost acknowledgment or ambiguous setup/cleanup reserve the
identity and leave private attribution. No numeric journal record grants deletion
authority. Child and aggregate accounting remain separate. Actual installed slice
persistence, deleted-dentry semantics and cancellation/kill proof remain NOT_RUN.

Internal review caught and repaired copied-observer FD closure, original-error
preservation and an invalid kernfs nlink assumption. This is not Claude review.
Thirty observer/quarantine tests include actual pipe transport and fail-closed
ownership/counter/acknowledgment cases; the affected119-test group passed.
Registered discovery floor becomes1892 across105 modules, preserving the1828
baseline. Frozen evidence follows separately; discovery is not passing execution.

A separate causal run passed167 tests with1393 pre-existing zombies before and
after, zero new zombies. Two demonstrated fixture leaks were repaired: Git auto
maintenance now stays disabled in disposable commits; supervisor-death tests use
an isolated clean subreaper and require exact owned-process reaping/absence.
Failure cleanup signals all verified children before waiting and preserves errors.
Existing orphaned processes under the platform's non-reaping PID1 were not touched;
not all historical individual-process provenance is established. No reusable clean
snapshot or fresh-task restoration is claimed.

Six original findings remain REPAIRED_PENDING_REVIEW, three remain OPEN. Claude's
frozen5e62c8e3 target and original3c1ae555 coverage are unchanged. New component
deltas need their own combined review. No privileged account/service, application,
credential release, browser, backup, APPLY, DRAFT, packet, restart or restore ran.
Full supported-candidate authoritative/startup validation remains required.
Next: freeze and publish this tested delta, then continue independent application
runtime closure work. Browser sandbox/identity/accepted-input compatibility remains
an explicit unresolved contract; do not use --no-sandbox or substitute runtime pins.
Railway and real purchasing remain unproved and separately unauthorized.

### 2026-10-27 runtime/worker implementation — NON-GREEN, review gates unchanged

Continuation base: `8842a9b7ec77619134af9881a814dd88f4ca004d`, tree
`04dd9127eb81a911e1b9a0aeb36f9f6b50926b9d`. The frozen Claude target remains
`5e62c8e3a7030e60f77108517f5f9e06c7fc06a3`; this descendant delta does not
extend that target or the original review's coverage.

The owner supplied original review attribution: Claude Code CLI 2.1.310,
session `session_01JyrJEUAi36GJ6AfNcmBBxV`, configured/last-served model
`claude-opus-5-5`, REQUEST CHANGES on `3c1ae555b82aa650011254a9b1f8e8c4367601bb`.
This is owner-supplied attribution, not account inspection. Verbatim text and
execution limitations remain unavailable; the 238-test count is not a GitHub
reproduction. The earlier entry's missing-attribution statement is historical.

Implemented root-owned actual CPython/stdlib/recursive ELF capture, source-bound
sealed memfd inventory, immutable read-only tmpfs root/pivot, projected exec and
consumer mapping verification. The delegated guardian now requires this closure;
S retains and compares its exact bundle identity. Existing Nix/image pins remain
unchanged. This proves only the diagnostic runtime when executed, not the
application/Node/Chromium closure, which remains UNSEALED.

The projected worker drops all five capability sets, locks securebits and uses a
fixed x86-64 seccomp policy that denies namespace/mount/cross-process-handle
recovery. Its actual static sentinel exec is followed by I/G readback of root,
capabilities, NNP, filter count, descriptors and executable. Nonempty groups still
refuse before effects. Kernel filter count is not exported BPF bytecode.
No conforming live worker-entry or delegated containment PASS is claimed.

Development focused tests: 334 passed; registered floor grows from 1828 to1862
in103 modules. Credential-free component projection/exec passed on Cloud with
18 mapped ELF files; host identity/groups/cgroup gates explicitly NOT_TESTED.
Frozen evidence follows separately. New explicit regression driver also checks
missing projected interpreter/libc refuse despite existing host copies.
Full native suite was not repeated; supported final-candidate full suite remains
required. No privileged activation, account/service provisioning, credential,
application, database or browser was started. Independent re-review is pending;
internal read-only Codex investigations do not satisfy it.

Next implementation: external lifecycle observer/quarantine and final aggregate
resource accounting. Service cgroups can disappear before final counters can be
read; retained FDs alone do not preserve readable terminal counters. A new owned
accounting envelope would require explicit review of its bounded native wiring
and scope; existing ancestor controllers/limits must remain unchanged. Six repaired
findings remain pending review; runtime, control exclusion and external cleanup
remain OPEN until their complete contracts and required evidence are satisfied.
Railway/commercial readiness and all production/business authorization boundaries
remain unchanged. A checkpoint is not completion; continue independent work.

### 2026-10-26 consolidated Claude remediation — REQUEST CHANGES, NON-GREEN

Owner reports actual external Claude review of `3c1ae555b82aa650011254a9b1f8e8c4367601bb`
with verdict REQUEST CHANGES. It does not cover b35c036d or this new delta. Its
238-test run is not GitHub environment reproduction. Original reviewer-reported
tool/model/session, exact finding numbering and execution limitations are not yet
available; requested while implementation continued, never invented.

Based on published b852181/tree d7c14ccc, this delta repairs PID1 parent-origin
stop, full final-supervisor entry checks, unreaped numeric-migration prerequisites,
signal-boundary descriptor cleanup and child/outer memory accounting. It adds a
real CLONE_NEWPID/cgroup_required regression with explicitly simulated cgroup writes
and a dedicated per-run identity path with dormant activation wiring. Shared-UID
native fallback refuses. Lost native acknowledgments or failed cleanup cannot
authorize account recycling. No account or privileged service was executed.

See [consolidated report](CLAUDE_REMEDIATION_2026-10-26.md) and the
[finding ledger](review/2026-10-26-consolidated-remediation/findings.json).
Published material `5e62c8e3a7030e60f77108517f5f9e06c7fc06a3`, tree
`6271745239da49a24e3664ed2623977a7d21de07`, was secret-scanned, ordinarily pushed
on this branch and freshly fetched with matching identities. Frozen hosted
301/301, related88/88, startup10/10 and imports18/18 passed. Eleven actual
CLONE_NEWPID lifecycle cases passed on Cloud with simulated cgroup migration;
the source/tree and changed-file hashes stayed unchanged throughout execution.
Discovery/floor1828 in101 modules is not a full-suite pass. The later evidence
descendant changes documentation only and skips CI.

Exact GitHub run40403625770/job121855637415 passed focused301, then its separate
PID1 capability step exited78/NOT_RUN; review gate SKIPPED, overall FAILURE.
The public digest matches a source-derived unshare return1 report, recorded as
reconstruction rather than direct log read. Errno/kernel-policy cause unobserved.
No unchanged retry or restriction bypass. Local gate check separately exited78.
See the [one combined review package](review/2026-10-26-consolidated-remediation/README.md).
Ledger: six REPAIRED_PENDING_REVIEW, three OPEN, zero VERIFIED_CLOSED or explicitly
deferred. Independent Claude re-review is pending and has not been invoked here;
internal reviews do not satisfy it.

S namespace readback against nondumpable children is unproven and may refuse.
Actual cgroup migration/external full-service kill-path cleanup remain unproved.
Dedicated identity alone does not exclude same-UID workers from controls; runtime
closure/worker isolation remain missing implementation, UNSEALED. Privileged
activation and credential release remain disabled. Sentinel/browser/BackupV2/APPLY/
DRAFT/packet/restart/restore NOT_RUN. Full supported-candidate authoritative suite
remains required; the unchanged native-Cloud pg_dump failure was not repeated.
Canonical phase numbering, production/business boundaries and historical evidence
are unchanged. Next: consolidate actual review metadata and perform the one exact
read-only re-review before any privileged same-host proof.

### 2026-10-26 approved empty-groups bootstrap implementation — WIP, NON-GREEN

New authority: the owner approved a minimum native bootstrap on the ephemeral
GitHub Ubuntu host, with independent Claude review of this delta BEFORE privileged
live execution. This resolves the provisioning decision in the preceding entry.
Codex remains sole writer; no second owner approval is needed solely on success.

Based on published `010aef5baf02f1c9bc038583f59cb314d6e8ee97` (tree
`42228c6217d1d51f1bb15da231d508cac0399703`), this implementation adds native-only
two-stage setpriv planning, a stdlib post-drop launcher, same-process identity and
access readback, explicit owned system-manager delegation, bounded collection and
failure cleanup. All five host capability sets must be zero before repository
child dispatch/Git. Existing identity, trusted PostgreSQL, namespace, stopped
enrollment, source binding and release assertions remain. Ancestor mutation is
refused. Exact privileged argv is dormant; CLI/workflow exit78 before any service
until independent review. No root repository code or live bootstrap was executed.

Published/tested material: `b35c036d06b5db495cec297a6b928417b82cffae`, tree
`f7162be46d70caa70adc0507f39dedc0275dfeb2`. Ordinary branch-only push and fresh fetch
verified; main/PR24/recovery refs unchanged. Frozen hosted272/272, related88/88,
startup10/10 and imports18/18 pass. Clean HEAD/hashes stayed unchanged during tests.
Discovery/floor1799 in99 modules is not a passing full suite. This later closeout
changes documentation/evidence only and explicitly skips CI. See the
[bootstrap report](EMPTY_GROUPS_BOOTSTRAP_2026-10-26.md) and
[exact new review package](review/2026-10-26-empty-groups-bootstrap/README.md).
Exact GitHub run40384581205/job121789355348 passed the focused step whose frozen
workflow asserts272 clean executions; the review gate then exited78 as designed.
Overall job FAILURE, not containment success. Public per-test logs/gate stdout
require sign-in and were not read; observed step states and the exit78 annotation
are retained separately from the local raw frozen logs. No service is reached.
Historical1765 discovery, prior failed native runs and container50/50 remain
separate evidence. No unchanged native-Cloud full-suite rerun occurred.

Independent Claude review NOT_ASSESSED. Internal Codex reviews are internal only.
Live bootstrap/containment/stopped enrollment/privileged cleanup NOT_RUN; exclusive
cgroup access unproven, same-UID race limitation preserved, runtime UNSEALED.
Sentinel NOT_RUN, release WITHHELD, browser/BackupV2/APPLY/DRAFT/packet/restart/
restore NOT_RUN. Railway NOT_PROVEN. No phase or production business scope changed.

Next executable action: read-only independent review of the exact published new
delta, then reviewed activation and a bounded credential-free same-host proof.
No approval request is pending for the already-approved provisioning contract.
Proceed with sentinel/release and synthetic business acceptance only when their
applicable gates pass. Existing production/deployment/private-data/Shopify/real
purchasing/main/PR24 boundaries remain unchanged.

### 2026-10-26 critical-path enrollment implementation — WIP, NON-GREEN

Published/tested material: `3c1ae555b82aa650011254a9b1f8e8c4367601bb`, tree
`3de6508ec0b173b575b7ce4cacc73129af9011a7`. Ordinary branch-only push and fresh
fetch verified. This later closeout changes documentation/evidence only; its
commit uses [skip ci] to avoid another unchanged hosted refusal. No new test or
capability PASS is inferred for that documentation tree.

The hosted platform now has measured native PostgreSQL16.15 and owned writable
memory/pids delegation in the same unprivileged user-service launcher. Material
af6afca388f8020ea8ef5b079850d47bf425af52 proved those prerequisites; its later
mapped-identity assertion refused. The assertion was preserved.

Exact final GitHub run40372140134/job121745375279 binds that material and passed
focused238; overall result FAIL. Identity: nonroot UID consistent=true, GID
consistent=true, supplementary_groups_empty=false. The source-bound identity gate
stopped BEFORE controller writes, host probing or namespace creation. Provider/
payload counts0, release WITHHELD. Owned user-service NOT_FOUND_OBSERVED.
Canonical2373-byte report SHA256
6d731daa925240f59b53dbe1c1f5e87520d3ac1a621fe59362b11c218b63bc2f and all13 source
hashes were independently reconstructed/verified by root and internal host_audit.
This is a supported-launch identity limitation, not a namespace kernel-policy ban.

Task2 now wires the owned cgroup lease into the optional strict namespace mode:
sealed mode, lease-before-fork, ARMED then stopped I, stopped G while S enrolls I,
generation-bound acknowledgment, checked cgroup path before I resume/PROBE,
retained exact I/W pidfd/start/NSpid/membership/limits/OOM evidence, and group
reaping before empty lease cleanup. Namespace-only mode remains non-authorizing;
explicit cgroup mode cannot fall back. The detached sentinel is still unexecuted,
runtime unsealed and all credential gates withheld. Exclusive delegation access
remains required; the component does not defeat hostile same-UID pathname races.

Exact frozen hosted238/238, related88/88 and startup10/10 passed, with source
hashes and clean HEAD unchanged during execution; includes17 enrollment tests. A real disposable
G/I subprocess test covers actual stops and enrollment/ACK/resume failure cleanup
with explicitly simulated cgroup writes. It is not live cgroup acceptance.
Discovery/floor is1765/98modules with no registration error. Imports18/18 pass.
The full native suite was deliberately not rerun to reproduce its known refusal.
No unchanged full native rerun; historical df147b2 NON-GREEN and container50/50
retain their original executed-source attribution.

[CRITICAL_PATH_CHECKPOINT_2026-10-26](CRITICAL_PATH_CHECKPOINT_2026-10-26.md)
and [review evidence](review/2026-10-26-critical-path/manifest.json) preserve source,
raw logs, historical errors and the production rollover/cutover proposal. Pricing
production source/flags and all dependencies/lockfiles remain unchanged. Current
approved catalog/inventory/prior-day sales/incoming/November terms are unestablished.
Claude independent review NOT_ASSESSED; internal Codex scoped reviews do not count.
Browser confirmation/BackupV2/APPLY/review-edit-reject/two vendor DRAFTs/three lines/
14 packet members/$289/restart/restore/resource acceptance NOT_RUN. Railway NOT_PROVEN.

Next executable action: independent Claude read-only review using
[the exact review package](review/2026-10-26-critical-path/README.md). The next
live prerequisite needs owner-approved supported
provisioning that starts the same unprivileged launcher with supplementary groups
already empty, before unprivileged GID-map denial. User-manager NNP stays enabled;
no setgroups workaround, sudo, root application or kernel-policy change is enabled.
The concrete proposed launcher contract is in the checkpoint report. No official
phase changed, no main/PR24/production/deployment/private-data/Shopify/purchasing
operation occurred, and no automatic future resumption is promised.


### 2026-10-26 trusted-tool repair and container fixture proof — NON-GREEN

Published material: `df147b2085283048afed1084686e3ccd20b99fe8`, tree
`07e7ebe710523e60c6293f28ed8bec58d495229e`. See
[CLOUD_VALIDATION_CHECKPOINT_2026-10-26](CLOUD_VALIDATION_CHECKPOINT_2026-10-26.md)
for the exact review range, raw scanned synthetic evidence, source/dependency
identities, publication proof, cleanup cases and independent-review package.

Ordinary trusted PostgreSQL executables now require root-owned ancestors;
otherwise a user-owned directory could replace a root-owned program. Four new
regression methods raise discovery/floors to 1,678 in 94 modules. The historical
managed Nix-store exception is unchanged. A reusable unprivileged, network-none,
read-only container fixture runner uses genuine PostgreSQL 16 tools, raw source
binding and full-ID-owned cleanup. A nested verifier dependency failure was
fixed by retaining the locked virtualenv interpreter; its failed run is retained.

The exact material's native full run discovered 1,678, executed 1,667 and passed
1,665: one failed method, one method error and one class-setup error (two error
events), leaving 11 transfer methods unexecuted. No skips/xfail/xpass or module,
teardown/subtest errors. Exit 1, 1,027.513 seconds, no timeout; six frozen source
hashes match. Trusted host pg_dump refusal still stops test09 before APPLY;
test10's 9.5000-versus-30 failure is the dependent fixture state. Do not weaken
these checks or add results across environments to call the suite green.

Separately, the exact committed container runner passed 50/50 (19 backup + 31
real PG integration methods) in 88.144 seconds, including Backup V2/APPLY and
distinct-cluster transfer/restore. Startup passed 10/10 and imports 18/18.
This is CONTAINER_FIXTURES_ONLY, not hosted browser acceptance. All owned test
containers/services/databases were removed; old eight zombies and six
unattributed volumes remain documented. No snapshot was published.

Public GitHub run40348308393/job121661125981 binds this material push and
workflow bytes: checkout/source/Python/focused151 gate succeeded; the intentionally
non-authorizing namespace diagnostic failed with exit1. Detailed JSON/cleanup
logs require sign-in; API returns Forbidden. Do not infer a specific GitHub
host restriction from the exit code. Native Cloud was separately measured:
UID1000 has no supported installer or writable delegated cgroup; all three
visible cgroup directories/controls are root-owned and unwritable.

Task2 cgroup lease/stopped PID1 enrollment/exact I-W membership, limits and OOM
proof, retained sentinel execution and one-shot release remain incomplete.
Hosted provider was not invoked. Tasks4–9/browser/289-dollar canonical scenario/
integrated restart/restore/resource acceptance remain NOT RUN. Independent
Claude review is NOT ASSESSED; internal Codex reviews are not its substitute.
Railway compatibility is NOT_PROVEN. Main, PR #24, workflows, dependency
manifests/lockfiles and official PHASE_STATUS are unchanged by this checkpoint.

[PURCHASING_CRITICAL_PATH_2026-10-26](PURCHASING_CRITICAL_PATH_2026-10-26.md)
separates missing implementation from current-data evidence. Owner edit/reject,
tier recalculation, net-need arithmetic and separate vendor drafts exist;
production mapped-offer integration and general FUTURE-to-CURRENT rollover do
not. November 1 rollover precedes the November 9 objective. Current catalog,
inventory/sales, approved November terms and reconciled incoming have not been
established by verified current evidence.
No delivery or real-purchasing readiness claim is supported.

Next unblocker: supported Cloud provisioning of genuine system PostgreSQL16
programs and a writable cgroup subtree for the same reviewed launcher, plus
attributable independent review. Verify those capabilities, then continue the
owned lease/stopped enrollment/sentinel/release path without a privilege broker
or weakened guarantees. The explicit container fixture command is reproducible
now; it grants no later release authority. No production/deployment/private-data,
Shopify, purchasing, main/PR #24 or other operational boundary changed.

### 2026-10-23 portable fixture checkpoint — NON-GREEN

The metadata recovery is complete and published as recorded below. Continued
test repairs are frozen at `b236f759fe1754358df976ef36feb9c4a4a0bca2`, tree
`01e81038c415104af8719065db87160cfd26b7e7`. See
[CLOUD_FIXTURE_CHECKPOINT_2026-10-23](CLOUD_FIXTURE_CHECKPOINT_2026-10-23.md)
for source/review identities, test accounting, bounded log hashes and publication.

The completed full authoritative run executed the exact candidate above on
2026-10-23, 18:33:15–18:49:30 UTC: **1,674 discovered = 1,663 executed + 11
unexecuted**. The executed methods are **1,661 passed + one failed + one
errored**. Two reported error events comprise that method error (database 09)
and one transfer class-setup error, which blocked all 11 transfer methods.
There were no module, teardown or subtest errors; skips, expected failures and
unexpected successes were all zero. Runtime was 971.814 seconds, exit 1,
without timeout. The runner correctly rejects discovered/executed mismatch.

All ten frozen file hashes still match; HEAD/tree and the worktree stayed
unchanged. Exact candidate startup validation passed 10/10. The full-order
runtime lifecycle check passed. Acceptance remains **NON-GREEN**.

The run removed its exact synthetic PostgreSQL container and reaped 156 owned
descendants. A separate post-run and post-installer native inventory found zero
live database/browser/application processes, Docker containers, temporary
database directories, traversal errors or host projection paths. Eight
nonrunning database/browser zombie entries from the earlier interrupted attempt
remain under PID1; this account cannot reap foreign children. Six pre-existing
anonymous Docker volumes remain unattributed and untouched. No environment
snapshot was published, and this inventory does not claim their contents are safe.


Production Nix/catalog pins and validators remain unchanged. Disposable runtime
and pristine PostgreSQL fixtures now exercise the actual checks portably. The
private-proc lifecycle uses an isolated owned test supervisor, preserving exact
identity/no-residue assertions and proving timeout cleanup without reaping an
unrelated parent child. Six new methods bring discovery/floor to 1,674 in 94 modules.
Application source, manifests, lockfiles and workflows did not change.

Remaining PostgreSQL blocker: extracted user-owned pg_dump fails the unchanged
trusted-executable check. Database 09 stops before applying 30.00; database 10 sees
the initialized 9.50 and fails as a consequence. Transfer setup blocks11 methods.
Do not fake tool ownership or weaken the expected price or security validator.

Native cgroup controllers are present but usable writable delegation is absent.
Task 2 still lacks stopped enrollment, exact limits/membership/OOM proof, sentinel
execution and one-shot fabricated release. HOST_CAPABILITY remains
FAIL/INCOMPLETE_PREFLIGHT; runtime remains HOST_RUNTIME_UNSEALED. Browser/restart/
restore is NOT RUN and Railway is NOT_PROVEN. GitHub Actions observation is
UNVERIFIED because the API path hit proxy 403. Internal Codex review is internal;
independent Claude review remains NOT ASSESSED, with an exact candidate prepared.

Next: on a supported host, validate genuine root-owned PostgreSQL 16 programs
using the unchanged validator, rerun the 31 affected integration methods, and
continue same-launcher cgroup/sentinel work only with supported delegation.
Full validation and independent review remain mandatory after material repairs;
Tasks 4–9 stay gated. No official phase advanced. No production, deployment,
private-data, main/PR #24, Shopify, supplier or purchasing authorization changed.


### 2026-10-23 metadata recovery published — NON-GREEN

The owner-approved five-commit metadata repair is published and freshly fetched
at `0302ca1d75ecd4bebdefd29fe8bb33a32af2a760`, unchanged source tree
`f09ec211b168284a50920df2c4daf3c017414995`. The published base remains
`99f265e9ab12dfcd970b3072a57d5f2c5163cc07`. See
[METADATA_RECOVERY_2026-10-23](METADATA_RECOVERY_2026-10-23.md) for the complete
old-to-new map, identity provenance, byte/tree/ancestry verification, scan and
publication evidence. Original private metadata and the bundle remain private.

This supersedes the publication blocker below, without rewriting historical
test evidence. The retained run has 1,668 discovered / 1,637 executed / 1,632
passed / one failed method / four errored methods plus three class-setup errors.
The 31 blocked methods are database18 + price-stage2 + transfer11. Seven errors
are events, not seven additional executed methods. Acceptance is NON-GREEN.

Next executable work is the authorized portable test-fixture/accounting repairs,
then the existing Task2 cgroup enrollment/sentinel/release implementation. Keep
production runtime/catalog pins, fail-closed validators and real tampering
assertions. The owner authorizes portable lifecycle tests; Cloud need not imitate
the old Replit EPERM failure. Supported writable delegation remains unproven.
Tasks4–9 remain gated; independent Claude review remains NOT ASSESSED. Codex is
the sole writer; no production/deployment/private-data/purchasing scope changed.

### 2026-10-17 retained namespace and projection checkpoint — ACCEPTANCE INCOMPLETE

This entry supersedes the diagnostic-prefix status below. Codex Cloud remains
the sole writer. No official milestone advanced; PHASE_STATUS is unchanged.
The seven-file recovery was reviewed selectively, without merge or cherry-pick;
its disposition remains in [RECOVERY_REVIEW_2026-10-17](RECOVERY_REVIEW_2026-10-17.md).

Local reviewed material checkpoint: `593926c355dc4bd23ea5b190e7d364b3e2074f91`, tree
`c10783fb6a41664d827cdd09a13f99416cb50c77`. A clean detached local source-bound
diagnostic completed with cleanup and the same FAIL/WITHHELD status; it was
not a GitHub event or hosted acceptance run. The following documentation-only
checkpoint preserves that evidence.

Implemented and measured in disposable native Cloud resources:

- Retained supervisor → guardian → namespace PID 1 → stopped PID 2 topology,
  exact UID/GID maps, independent namespace/process identity observations,
  private propagation and private procfs with nosuid/nodev/noexec. The mapped
  guardian re-execs the current host Python through verified descriptors before
  forking: a fork alone retained the old memory-namespace ownership and made
  independent inspection of nondumpable descendants fail. This diagnostic
  host runtime is explicitly UNSEALED, not an accepted payload closure.
- A namespace-local tiny tmpfs projection contains only the fixed 341-byte
  static ELF sentinel. Measured read-only/nosuid/nodev/executable flags, EROFS
  on write, exact inode/device/mount identity and owned teardown. Both staging
  and leaf mounts are private to the disposable namespace. The sentinel has
  **never executed**. Projection materialization is not pre-exec containment
  proof; stopped cgroup enrollment must precede any eventual sentinel exec.
- Abrupt init/supervisor death before and after attachment left zero host paths.
  A moved owned mount was removed by its held identity. A same-content foreign
  bind mount was preserved and caused CLEANUP_FAILED. Empty or unterminated
  mount evidence now refuses before or after detach; it cannot prove absence.
- Pre-ownership prctl/signal refusal and cancellation produce bounded canonical
  diagnostic JSON. No raw exception or environment is emitted.
- Two minimal application security repairs: require canonical base64url token
  signatures (the old malformed-token test sometimes changed only unused pad
  bits); classify ENOENT/ESRCH during process-stat reads as process absence,
  while permission and malformed-record errors still refuse. The signature
  alias was not a replay bypass; one-time nonce checks remained effective.

Every diagnostic still reports HOST_CAPABILITY=FAIL, HOST_RUNTIME_UNSEALED,
WITHHELD, provider_calls=0, payload_processes=0 and execution_authority=false.
Cgroup and sentinel execution are NOT_RUN. Native component measurements are
not a GitHub-hosted acceptance run. The projection is torn down before its
observation is returned; it is not retained authority for later execution.

Validation, exact source identities, review disposition and resource inventory
are recorded in [HOSTED_PREFLIGHT_PROGRESS_2026-10-17](HOSTED_PREFLIGHT_PROGRESS_2026-10-17.md).
Current registration: **1,668 tests / 94 modules**. Exact hosted-focused modules:
36 source + 21 capability + 7 workflow + 65 namespace + 22 projection = 151.
Legacy acceptance implementation, browser worker and exact-EPERM assertions are
unchanged. Dependency manifests and lockfiles are unchanged. Application source
has the two repairs above; the original setup-only no-source-change description
below refers to the earlier checkpoint, not this later authorized development.

Current critical path:

1. GitHub rejected the first local checkpoint with GH007 private-author-email
   protection. Remote hosted branch remains 99f265e9ab12dfcd970b3072a57d5f2c5163cc07,
   tree c4beee642cb87f9b1c08f3c03d09111a0f635bc3. The owner exception to preserve
   originals and recreate only unpublished metadata/replay successors remains
   pending. No history rewrite, bypass or alternative publication occurred.
2. Complete Task 2 cgroup ownership/stopped enrollment/exact limits and membership/
   zero-OOM evidence, then actual sentinel execution and the fabricated 43-byte
   one-shot release gate. These are still **unimplemented**, not merely waiting
   for a host. Native Cloud has cgroup v2 but no writable delegation for UID1000;
   the GitHub Ubuntu runner is unmeasured. Do not create a new root broker,
   change cgroup permissions or weaken containment to bypass this dependency.
3. Preserve the full-suite failures from absent exact Nix runtime closures,
   legacy EPERM-versus-success expectation and PostgreSQL catalog mismatch.
   Matching PostgreSQL's minor version does not reproduce the accepted Nix
   catalog fingerprint. No runtime pin, fingerprint or security assertion changed.
4. Task 3 needs complete source-bound hosted capability PASS and attributable
   review. Tasks 4–9 (runtime closure, worker, Option B browser, backup/restore,
   resource/cleanup acceptance) remain NOT RUN. No external/Claude/Cursor or
   owner acceptance is represented by the internal Codex subreviews.

The next executable development task is the owned-cgroup/stopped-enrollment
integration at the existing Task 2 boundary, using an evidenced authorized
launcher privilege path. Publication and a usable delegation are separate
prerequisites to the remaining live proofs. Continue from this checkpoint;
do not repeat settled catalog investigations or infer acceptance from test code.

The consolidated [business-readiness matrix](BUSINESS_READINESS_2026-10-17.md)
retains historical corrected-V3 controls and current October data/commercial
blockers. Railway compatibility is NOT PROVEN; real purchasing is blocked.
A hosted synthetic workflow before November 9 remains conditional, with no
measured completion date. Operational purchasing by that date remains at risk.
No production application, private replay, production database, Shopify,
supplier transmission, deployment or purchase ran.

The tested Install script and Start skill are outside the checkout under
/workspace/.cloud-setup/buffalo and saved to the Cloud configuration draft.
Lightweight startup imports 18 modules and starts no service or acceptance run.
Saving a draft is not publishing it or proving fresh-task restoration; local-only
commits are not reliably restorable until the publication blocker is resolved.

### 2026-10-17 historical diagnostic-prefix checkpoint — FULL ACCEPTANCE NOT COMPLETE

The owner's long-horizon mandate authorizes one-writer Cloud development,
synthetic repairs, read-only review and non-force publication of recoverable
checkpoints. It does not accept incomplete gates or authorize production actions.
This entry supersedes earlier host-specific current-state claims; their historical
evidence is retained below. No official milestone changed; PHASE_STATUS is unchanged.

- Repository `Vedang1998/Buffalo-Procurement-System`, active branch
  `codex/hosted-synthetic-acceptance`. Verified starting commit
  `99f265e9ab12dfcd970b3072a57d5f2c5163cc07`, tree
  `c4beee642cb87f9b1c08f3c03d09111a0f635bc3`. The checkpoint containing this entry
  is an incomplete development checkpoint, not Task 3 acceptance. Publication was
  attempted but GitHub rejected it with GH007 because the
  pre-existing Git author email is private. No hosted run exists. The owner
  exception for recreating the unpublished metadata is pending; no history was
  rewritten. Future commits use the verified public GitHub noreply identity.
- Reviewed recovery `fe15815de527175b144cbbd61a2f9d4c16b5c72c`, tree
  `43d087cb1eb6121eee97d08dd8fbcaff4b39b2d5`, as a seven-file delta. Selected the
  useful source binder/tests/registration approach and hardened resource ownership,
  bounded output and cancellation. No merge/cherry-pick; no validation bridge adopted.
  [Recovery disposition](RECOVERY_REVIEW_2026-10-17.md) records each file.
- Added exact-source binding, a namespace prerequisite diagnostic and the minimal
  branch-only GitHub Ubuntu 24.04 workflow. Trusted repository/event/ref/SHA/ancestry/
  clean-detached assertions precede repository code. Pinned actions, read-only
  permissions, no persisted checkout credentials, isolated `-I -S -B` Python and
  scrubbed environments remain explicit. Exact focused populations are 36+16+7;
  skips, expected failures and unexpected successes fail the gate. No artifacts,
  secret provider, OIDC, production endpoint or payload release exists.
- The diagnostic **always returns HOST_CAPABILITY=FAIL** and WITHHELD. Successful
  namespace mounting is INCOMPLETE_PREFLIGHT, not a containment lease or PASS.
  Legacy observer and its exact-EPERM tests are unchanged. Native Cloud component
  evidence reached `mounted`, errno 0 and cleanup_complete=true with provider 0,
  payload 0, projection/cgroup NOT_RUN and execution_authority=false. That component
  screen was not source-bound hosted acceptance; commit/tree were null.
- Native Cloud differs from the command sandbox: native UID 1000 sees root-owned
  system Git and can mount private proc in new USER/MOUNT/PID/NET namespaces. The
  sandbox maps system ownership to nobody and exposes read-only UID maps/cgroups.
  Native cgroup v2 is read/write but current UID lacks an owned writable delegation;
  no sudo or connected user-systemd manager was available. No permissions,
  AppArmor/sysctls, cgroup ownership or security checks were changed.

Validation and review:

- Current registration is 1,573 tests across 92 modules: baseline 1,512 plus source 36,
  diagnostic 16 and workflow 7, plus two causal nested-fixture cleanup tests. Focused source/diagnostic/workflow/runner/floor/nested-fixture cleanup checks
  passed 97/97 after the cleanup repair; the separate reviewer independently ran 59/59 under `-I -S -B`.
  Startup hardening passed 10/10; earlier browser/source/merge regressions passed 69/69.
- The first complete native run (before setup repairs and the 23 diagnostic/workflow
  tests) discovered 1,548, executed 1,517, passed 1,490, failures 11/errors 22, all skip/
  expected-failure/unexpected-success counters 0. Its log SHA256 is
  `09e0ab324ed3904f79f008d193bb7119652098f18eea3a9b56279debca9d8b4d`.
  Two earlier interrupted runs are superseded diagnostics, never PASS evidence.
- The second completed native run discovered 1,571, executed 1,540, passed 1,535,
  failures 1/errors 7, all other abnormal counters 0, in 777.771 seconds. Log
  SHA256 `f84b598caf9e45600588f91442de8547b0b6a69f30de7fb301927c51eecc5855`.
  Remaining causes were four absent exact Nix runtime checks, unchanged historical
  EPERM expectation versus actual native mounting success, and three catalog
  fixture setup errors leaving 31 tests unexecuted. Full acceptance remains FAIL.
- The first full-suite attempt after the nested cleanup repair was interrupted
  by a Cloud environment restart during the historical database tests. It has no
  final summary and is not completed validation. The stopped owned container was
  verified (synthetic database/user, loopback command, host networking and tmpfs;
  exit 255/OOMKilled=false), then removed including its environment metadata.
  The restart cause is not established; environment configuration remained an
  unpublished draft. Source/tools survived and 14 imports plus required modes
  were reverified. Interrupted log SHA256:
  `fa4d12cbdcca0f07d31b75ba94d256c4c6d50f1dbc7f6e7f4d0749afe76fd606`.
- Final clean retry after all code changes and the restart discovered 1,573,
  executed 1,542 and passed 1,537, with 1 failure and 7 errors in 771.885 seconds
  (exit 1). Skips, expected failures and unexpected successes were all zero.
  The same four exact-Nix-runtime errors, historical EPERM mismatch and three
  catalog fixture setup errors remain; 31 tests did not execute. No fixture
  cleanup errors occurred. Log SHA256:
  `97eecbe36154fe9177c27e7b6d7f7ad800d9675fe0bfbeea802d0afc57ee5c50`.
  Startup validation again passed 10/10; its log SHA256 is
  `684a2c8e6282975a75626fe0e40afece3ca25536f07857ead4ceac8335d22b74`.
  The read-only reviewer verified these summaries and the unchanged reviewed
  source/fixture hashes. This is completed failed validation, not acceptance.
- Setup diagnosis corrected local modes only (post-merge hook 0755; inert browser
  worker 0644) and uses umask 0022 only for synthetic test processes. Exact production
  mode validators were preserved. 142 affected tests passed while three native-PG
  classes initially failed setup. Extracting tools/support from the existing exact
  PostgreSQL 16.14 image made those classes reach the existing catalog-fingerprint
  refusal; installing a Docker server alone was insufficient.
- Fresh disposable read-only catalog measurements established 141 views and 3,297
  routines on both public builds. View hash matches the pin on 16.14 and 16.9.
  Routine hash 16.14=`546654ce1aeef28739988a7d81bf391f51d194f25ea84b93dd7fc60fbc71ef57`;
  Debian 16.9=`7e6bc3de9d639c9e9e5f6f3651bcec2ad0af5fbc3d43bbf00889468f9282bfb8`;
  required=`78d732c718df86f8709d3d69b3dc74b9ae96e5ce0a69a1223e2b0265acd22387`.
  The accepted prior host used a Nix 16.9 build; matching the minor version alone
  does not recreate the accepted fingerprint. No hashes, role checks or fixtures
  were changed to authorize a different catalog.
- One existing private-browser test fixture lacked the production launcher's
  subreaper prerequisite and unconditional HTTP cleanup. It now establishes/
  restores the incoming subreaper state and independently registers shutdown,
  close and join. No browser assertions or production cleanup checks were weakened.
  The reviewer verified incoming subreaper 0 and 1 restoration.
- Final resource inventory found a second existing fixture defect: the price-stage
  class manually invokes nested database setup before registering any outer
  cleanup. Catalog refusal skipped the stop callback; a TemporaryDirectory
  finalizer then removed a live database directory. The orphan exited before an
  identity-bound cleanup verifier could act; that verifier correctly refused the
  changed identity. No signal was sent to an unverified process.
  The writer registered the cleanup bridge before setup, registered storage
  cleanup immediately and propagated collected nested cleanup errors. Two causal
  tests independently pass: stop precedes removal exactly once; setup and cleanup
  errors both remain visible. A live disposable nested-setup check retains its
  catalog error (0 tests, 1 setup error, exit 5) and separately proves one descendant
  stopped/reaped. The final full wrapper uses an external subreaping supervisor.
  Fixture SHA256 `62b8407ca961c3b02c1694bdaac54a49f6ab44fa5a55f7fc9b46d7ae38a04aa4`.
- Separate read-only Codex reviews `recovery_review`, `acceptance_path` and
  `inspect_workflow` covered source ownership/cancellation, diagnostic/workflow
  authority and the business audit. Reproduced issues were fixed: unbounded Git
  capture, ancestor/mode races, actual SIGINT descriptor handoff, canonical stage
  filtering, signal-restoration failure precedence, prerequisite exception handling
  and expected-failure acceptance. Final reviews found no remaining P0/P1/P2 in
  their stated scopes. These are internal same-model-family subreviews, **not
  independent external, Claude/Cursor or owner business-rule acceptance**.
- Initial reviewed local source checkpoint:
  `af2acfc6c4a0a1025854c586d3328b6ef886584c`, tree
  `97d63d15ebadff0e686cf5f05eecce681dfe4c38`. Its attempted non-force push failed;
  remote acceptance branch remains the starting 99f265e9 commit/tree above.
  Hosted evidence is NOT RUN, not a failed measured GitHub capability result.
  Diagnostic/workflow hashes are recorded below. No application business source, dependency manifest or lockfile
  changed. Changed files are tooling, test fixture/registration, workflow and docs.
  Secret/private-data checks precede publication; no private records are included.

Exact reviewed source identities (SHA256):

| Component | SHA256 |
| --- | --- |
| Source binder | `5ff26df387b25a19e12680a41cd16c7de7f0ba86e3f9cb2525c258415fed81b6` |
| Namespace diagnostic | `cf13341b9c9f5c37ed156782e8e9fc4a3c4f7fe4100d2b9ebef9de3ebf04941d` |
| Diagnostic tests | `d16fc3fb9c564e3dd63ef868b4f7923a6a7525a1635f06af2fb146665bbd7136` |
| Workflow | `5ede9476d2a4f8f21fac99e1180755499d96b7902294661085796de8fb0ea8e8` |
| Workflow tests | `e94eb8b74e2c1e16d8c9d12e058027d27e1066ae052b5cd19f087f98a3a38449` |

Cleanup code checkpoint: `212a889340d25e5d36f4f49793ffb9190e015a5f`, tree
`09636b00a2ad3020dee1cb097d60288fb399d8f1`. Both local code checkpoints remain
unpublished because the first contains the GH007-rejected author metadata.
The subsequent documentation commit records completed evidence without changing
reviewed code. No published branch was rewritten or advanced.

Environment and cleanup:

The tested Install script and Start skill are saved outside the repository at
`/workspace/.cloud-setup/buffalo/install.sh` and `start-skill.md`, and in the Cloud
environment configuration draft. Tools are native Python 3.13.5, uv 0.12.3,
Node 24.19.0, pnpm 10.34.7, TypeScript 5.9.3, Docker 28.4.0, Git 2.52.0 and
PostgreSQL 16.14, plus provided Chromium 154.0.8037.57. All 23 locked Python packages are compatible; 14 import checks,
frozen installation, lock validation and JavaScript syntax checks pass. The 16.9
public image was only a diagnostic comparison, not a substituted acceptance
runtime. Saving configuration does not publish/apply it or prove fresh-task
restoration. No credentials are saved in scripts/configuration.

The final retry removed its owned synthetic database container and its external
supervisor reaped 154 orphaned test descendants. The final inventory found no
Docker containers, live application/browser/PostgreSQL test processes or owned
temporary database directories. Independent `/proc` review confirmed no live
PostgreSQL, Chromium or Uvicorn processes. Earlier attempts left stopped zombie
entries under the old non-reaping PID 1; the environment restart removed that
historical process state. No temporary credentials or running test resources
remain in the reusable environment. No production app, private research replay
or real purchase ran.

Remaining critical path and exact next action:

1. Continue approved Task 2: retain a new namespace lease with exact PID 1/PID 2,
   private-proc flags/host invisibility; add the tiny executable sealed tmpfs
   sentinel and owned cgroup v2 enrollment/limits/membership/zero-OOM proof; release
   the fabricated 43 bytes only after every same-generation attestation. Add stale
   resource, cancellation, foreign replacement and cleanup regressions. Cloud's
   delegation limitation blocks live proof here, not authorized implementation.
2. Measure that complete source-bound preflight on the approved GitHub executor's
   native launcher path. This diagnostic prefix cannot satisfy Task 3. Resolve the
   exact runtime/catalog and historical EPERM full-suite incompatibilities with
   accepted artifacts or separately reviewed narrow portability work; do not
   manufacture pins, success observations or loosen assertions.
3. Only after accepted full hosted capability PASS, continue Tasks 4–9: executable
   supervisor/worker, Option B browser2 DRAFTs/3 lines/14 members/$282+$7=$289,
   restart/restore/isolation/resource/audit/cleanup proof. Those totals remain
   historical synthetic controls, not a new hosted reproduction.
4. [The consolidated business audit](BUSINESS_READINESS_2026-10-17.md) preserves
   reviewed identity history and distinguishes historical September evidence from
   missing current inventory/sales/incoming, supplier mappings/packs/prices/fees/
   calendars, ABC/cost/availability and operational forecast authority.

Railway compatibility and real purchasing readiness remain NOT PROVEN. There are
23 calendar days to November 9; hosted synthetic delivery is plausible but not
measured end to end, while real operational readiness is at risk until current
inputs and commercial authority are resolved. No production completion date is
promised. No main change, PR 24 merge, Railway deployment, production DB access,
Shopify action, private transfer, supplier transmission or real purchasing occurred.

### 2026-10-08 enforced-runtime continuation — FAIL-CLOSED PRIVATE-PROC BLOCKER / INTEGRATED TASK 9 NOT RUN / NO PUBLISHED CANDIDATE

- The owner authorized continuation through exact runtime materialization,
  containment, fabricated release-boundary proof and the already-approved
  local Option-B Task-9 acceptance, with an explicit stop at a concrete
  external blocker. The permanent boundaries were preserved: no Railway
  mutation or administrator credential, external database, remote private
  payload, public endpoint, Shopify action, real purchase, supplier
  transmission, `main` merge, PR #24 change or Replit shutdown occurred.
  `procurement/docs/PHASE_STATUS.md` is unchanged because no official phase or
  program milestone moved.
- The final reviewed source candidate is
  `c4c837d43fe3437f5e4d43fe77fab5934a4aa074` (tree
  `0c300141d66fc81412a8f81d111c83d583dca285`) on
  `codex/railway-staging-delivery`. Its runner SHA-256 is
  `de133e3206a655295f70384fd6dfc01648da52338c8aea22d27ed7b23dff4328`
  and its focused-test SHA-256 is
  `8cec8e2dfcfbdc47235792782d4faa5e6ba73159ee03747366ba496e3e9ae340`.
  The exact test-runner and floor-guard hashes are respectively
  `c575fb7f5d1d6d6c43fc8cf97aecbe6884fa9660515ee10238055ed8342cc863`,
  `9e7c22d09cc6e25a8b64e1140c0190e2fe92d5437b78ff30024a465559a3f649`
  and `e2b5a3d38fc91591ca7c64885c27de93b68473e4f30c3d84a583c9ff20b0aaa3`.
- Exact source materialization remains non-authorizing. The uniquely sealed
  bundle contains 4,575 entries, 171,833,618 regular bytes and 173,499,779
  encoded bytes; its manifest SHA-256 is
  `1a176afff9196463367f3201f6e012ac874937a788abb325d9297ef890cd5edf`
  and bundle SHA-256 is
  `ff46c1cc615659888aeb9c01ad52aef00b45c595d87491646c00454cbb2a858c`.
  The independently reviewed detached-tmpfs projection primitive contains
  4,588 entries and 171,833,799 regular bytes, with projection SHA-256
  `1c142df8df4b6e9a775062c8fe718ff265025049835c4d69338d4e9b543fdbad`
  and policy SHA-256
  `b31f20961531fa21ec8056de9e2f6100b3fe4b55ab906fd170243f1a432a66f1`.
  Kernel-backed proof established exact held-root binding, read-only/nosuid/
  nodev sealing, executable-file semantics, cancellation cleanup and empty
  teardown. This proves projection construction only; no payload executed from
  it and it does not grant execution authority.
- The prerequisite guardian is a fixed, private, non-authorizing probe. Before
  clone3 or fork it now requires the dedicated supervisor's initial raw
  `/proc/self/environ` to be exactly 635 bytes, one public Nix-wrapper
  `LD_LIBRARY_PATH` entry and SHA-256
  `756362aa816bb8e4c40223056ecd1a1ec90d3dcb5d0657f72afc5f74984652e4`.
  Any ambient or credential-bearing initial environment stops before process
  creation. One signal mask spans fork ownership, caller lease assignment,
  continuation and up to two exact cleanup attempts. Deferred signal delivery
  happens only after cleanup; cleanup errors take precedence over cancellation
  and cannot be hidden by a pending SIGINT. Tests cover post-fork and
  post-lease signal delivery, transient cleanup retry, irrecoverable injected
  cleanup, foreign descriptor/process refusal, supervisor death and complete
  process-group reaping.
- A fresh live probe ran from the exact scrubbed supervisor environment. It
  rebuilt and revalidated the exact sealed bundle, observed clone3 `ENOSYS`
  (`errno=38`), then reached the approved private-proc prerequisite in a new
  user/PID/mount/network namespace. Both the fd-based `fsmount(proc)` path and
  isolated legacy `mount(proc)` path returned `EPERM` (`errno=1`). The guardian
  and namespace init were reaped, all held descriptors closed, and projection
  root, cgroup and FD inventories returned exactly to baseline. The returned
  observation was `projection_status=NOT_RUN`, `cgroup_status=NOT_RUN`,
  `credential_release_status=WITHHELD`, provider calls 0, payload processes 0,
  `cleanup_complete=true` and `execution_authority=false`.
- This is the concrete external stop condition. The accepted containment
  design requires a fresh private procfs; ambient `/proc` is explicitly
  rejected because it permits host-root/process escape. The credential-free
  stopped-guardian fallback makes clone3 `ENOSYS` non-blocking, and cgroup
  controller availability was not generalized into a blocker. Proceeding now
  requires either a platform permission change that allows the approved
  private proc mount or separately approved design authority for a privileged
  broker/proc-FD boundary. No weaker fallback was installed.
- Machine evidence on the exact candidate is PASS. Focused acceptance passed
  48/48; repeated guardian/environment stress passed 40/40; exact floor guards
  passed 3/3 plus 9/9; discovery equals the exact 1,512 global floor with local
  floor 48 and no registration/minimum error. The authoritative disposable
  PostgreSQL-16 suite passed 1,512 discovered / 1,512 executed / 1,512 passed
  in 1,434.556 seconds, with failures, errors, skips, expected failures and
  unexpected successes all zero. Its log SHA-256 is
  `c37f3218495aefc03a4faab433f3e5540d218f92617e7a0d3d5498b80aec127c`.
  Startup validation passed 10/10 in 0.004 seconds. `uv lock --check`, Python
  compilation, `git diff --check`, exact-hash checks and high-confidence
  added-line secret patterns passed. A disposable database directory retained
  by an intentionally interrupted superseded suite was proven stopped,
  unopened and task-owned, then removed; final projection, cgroup, process,
  descriptor and disposable-database inventories are clean.
- Earlier evidence is preserved rather than relabeled. The first 1,512-test
  attempt against `a98927d` produced 1,510 passes plus one failure and one error
  because a prior test's persistent child-subreaper state adopted the guardian
  namespace-init zombie; the identity-bound process-group cleanup correction
  is in descendant `fb189fb`. Later runs against `6fd808f` and `ea6bda3` were
  deliberately interrupted when independent review found signal-handoff and
  cleanup-error-precedence defects. Only the complete `c4c837d` run above is
  acceptance evidence.
- Independent read-only reviews `final_broad_review` and
  `final_checkpoint_review` re-anchored on the exact final commit/tree/hashes,
  reproduced the prior cancellation failures, and reported no remaining
  P0/P1/P2. These are attributable internal independent reviews, not an
  external/Claude review. They add no authority beyond this fail-closed local
  checkpoint.
- Gate state is therefore: sealed source **PASS**; detached immutable
  projection construction **PASS**; actual contained execution environment
  **NOT RUN**; containment prerequisite **FAIL** on the external private-proc
  permission; credential/capability release **NOT RUN / WITHHELD** (the safety
  invariant that the provider was never called is **PASS**); browser, Backup
  V2, APPLY, DRAFT/packet, private research replay, restart/restore and combined
  resource acceptance **NOT RUN**; cleanup **PASS**; focused/full/startup
  validation **PASS**; independent checkpoint review **PASS**. Integrated Task
  9 remains incomplete and no phase is complete.
- Publication remains **FAIL / no published candidate**. The local branch is
  ahead of tracked origin
  `bfcd2bc8f0da5c33b1f63bae59737ad19057a3dc`; `gh` is unauthenticated and the
  configured SSH transport has neither a known-host record nor a private key.
  No blind push, history synthesis, new PR, PR #24 mutation or `main` mutation
  was attempted. The exact next authority boundary is platform/broker approval
  for private procfs, followed by rerunning the still-NOT-RUN containment,
  credential-release and integrated Task-9 gates on a newly frozen candidate.

### 2026-10-06 authorized continuation — CLEANUP P2 RESOLVED / SEALED SOURCE MATERIALIZATION PASS / IMMUTABLE PROJECTION AND INTEGRATED TASK 9 PENDING

- The owner authorized completion of enforced runtime materialization,
  containment, sentinel release-boundary testing, and the already-approved
  local Option-B Task-9 acceptance without another approval stop. The hard
  boundaries remain unchanged: no Railway mutation or administrator
  credential, external database, remote private-data transfer, public
  endpoint, Shopify action, real purchasing, supplier transmission, `main`
  merge, or PR #24 change. The implementation and handoff baselines resolve to
  full commits `06a0339a053f278cb35193eca8a1032a6905ee37` (tree
  `0862a9f8eee1c10dc42cd2ba5392cec2df96cbf3`) and
  `9669bc4624097571dde0b6b4aa41489c3f8391ec`, respectively, with the latter a
  descendant of the former. The reported 1,496-test result remains bound to
  `06a0339`; it is not being re-described as runtime, browser, research, or
  integrated Task-9 evidence.
- A secret/private-payload scan of the 37 commits newly publishable from the
  tracked remote found 185 blobs / 13,817,027 bytes, zero secret findings,
  zero private-payload candidates, zero binaries, and zero oversized blobs. A
  non-force publication attempt failed before authentication because this
  environment has neither the required GitHub SSH trust/authentication nor a
  logged-in `gh` session. Nothing was published; the local continuation is not
  a remote candidate and PR #24/main remain untouched.
- The documented late-visibility cleanup P2 in the frozen dependency observer
  is structurally eliminated. Dependency input now comes from the exact
  non-mutating command `docker image save` against frozen image
  `sha256:64b2f821aaa12b2c4297f4d28e4f112d98698f204716f36ac81500974ebc0a6f`.
  The observer creates no container, volume, network, name, event lease, temp
  archive, or daemon resource, so an interrupted command cannot commit a
  later-visible cleanup target. It authenticates the exact image config,
  ordered 16-layer identity and every hash-addressed blob, applies bounded OCI
  whiteout/opaque-directory and replacement semantics, and then reuses the
  strict METADATA/RECORD/tree closure validation. The immutable result retains
  exact bytes plus winning-layer provenance for 836 source entries and 833
  selected entries (23 distributions, 731 RECORD rows, 31,726,568 selected
  regular bytes), with selected-tree SHA-256
  `3c20c381aacf01fd0de297286ce26aad1a2a13d538a0dcbc8eca8d30e81e22a3`.
  Held `uv.lock`, `pyproject.toml`, and `Dockerfile` descriptors bracket export
  and parsing, including cancellation and drift paths. The observer remains
  private and returns `execution_authority=False`; materialization and launch
  authority are intentionally still absent.
- The exact reviewed source hashes are
  `74b349f2db18a582b4007963283483392efa2d75102ec712a7ae8b01853f6390`
  for `run_local_staging_acceptance.py` and
  `55f7197ce07fc815186b89d6d14a15fe69f343b1235711a9282f380f7a269df2`
  for its focused tests. The floor files remain
  `c102049468ad435bc90e2fc035d1c6962fda9fc761cedb57bfa29afd103b0feb`,
  `a1ccd71d15de9eb99a14a17be932f31a767895bc3871660d4a2b50a98c9ffa25`,
  and `0f088327b20c97f2ebd8c73f869c3b0e4619e433e7615e978781ec507c930156`.
  Focused acceptance passed 34/34; discovery is exactly 1,498 with local floor
  34 and no registration/minimum errors; both exact floor guards passed. Live
  read-only image observations matched every count/hash, used only Docker
  version/info/image-inspect/image-save, left canonical container/volume/image/
  network inventories and the Docker config root unchanged, leaked no file
  descriptors, and peaked at 691,124 KiB RSS. `py_compile`, AST parsing, and
  `git diff --check` pass. The full 1,498-test execution is not yet claimed.
- Attributable read-only reviews were performed against those exact hashes by
  `p2_image_export_test_review`, `p2_image_export_parser_review`, and
  `p2_image_export_security_review`. Review found and remediation closed a
  cancellation window between source `open` and ownership recording and a
  root-level OCI opaque-whiteout semantic gap. Each reviewer re-anchored after
  both fixes; all three final verdicts report no remaining P0/P1/P2 in this
  scope. Their reviews do not cover the next materialization/containment code.
- The next bounded checkpoint is committed as
  `b7a3796f53c9be0ee221e09e8565feca3a1d0ec2` (tree
  `52c57c701e1ca4ebce1dfe97fd4f375b326faecc`). It retains, revalidates, and
  canonically maps the exact eight direct-CPython startup records, full named
  stdlib tree, authenticated `/app` source tree, 833 selected third-party
  entries, and both held browser-audit programs. Authenticated application and
  dependency roots retain their exact mode, ownership, and winning-layer
  provenance; every remaining generated parent is explicit and bound to a
  fixed parent policy. Runtime, dependency, application, audit, root, and
  per-path image-layer identities are independently recomputed before sealing.
  The combined source aggregate is exactly 4,242 entries and 150,061,406
  regular bytes. It is encoded into a uniquely named, linkless, mode-0400,
  read-only memfd with all four seals; the encoded size is 151,612,957 bytes,
  manifest SHA-256 is
  `018b0e202da8c2dfd2868e1bcc4841f1ec3fb4173a1d2c93d0d6c2944707d9ce`,
  and bundle SHA-256 is
  `a7ea8a1d3472a897ab24c860f1ef530e1b71bf9f70763a729170c140a96d842d`.
  Generic sealed inputs cannot acquire the separate exact-frozen token. Every
  path preserves `execution_authority=False`; no process, frame, credential,
  capability, or executable projection was added.
- The reviewed file hashes for that checkpoint are
  `8e3de0002c1c4049e1813a92b57acf347cd11df8c33fe7e2d266ca154e58305b`
  for the runner and
  `d665f08f3452fdc55e73c1041cb2829aef432cbf0d3e1a0aa069012ba2aa8b2a`
  for focused tests. Focused acceptance passed 41/41; exact floor checks
  passed 12/12; discovery is exactly 1,505 with local floor 41. The real
  read-only frozen-image path reproduced every aggregate value above, peaked
  at 921,040 KiB RSS, and created no Docker resource. Regression evidence
  covers malformed/deep inputs, component and parent bounds, symlink cycles,
  provenance drift, arbitrary-versus-frozen authority, cancellation at every
  descriptor stage, stale/reused descriptor refusal, and cleanup of rejected
  fd-0 and over-limit allocations. `py_compile`, AST parsing, and
  `git diff --check` pass.
- Attributable read-only reviews by `materialization_test_review`,
  `materialization_security_review`, and `materialization_final_review`
  re-anchored on those exact hashes and found no remaining P0/P1/P2 in the
  sealed-source scope. This is not yet an executable runtime projection. The
  native-extension DSO closure (including observed OpenSSL, zlib, bz2, lzma,
  UUID, and pthread dependencies), loader/preload/hwcaps behavior, NSS/locale/
  gconv lookup surfaces, and private read-only filesystem projection remain
  mandatory next gates. No later code may promote this source aggregate to
  execution authority without pinning or explicitly masking and reattesting
  those surfaces.
- The native-runtime source checkpoint is committed as
  `9b7079623a60ff971942706054d5555d188cb969` (tree
  `d728551c38097b75d943d7c600c59aa3e9895edd`). It extends the sealed source
  aggregate with the exact recursive native dependencies of the retained
  CPython, stdlib-extension, and 20 selected third-party ELF objects: 304
  native entries (287 regular files, four directories, 13 symlinks) and
  21,772,212 regular bytes. The native manifest SHA-256 is
  `f05a1558c91a1a8979a5f9251fc52bc3b0063d1dcfa99661457c54fadf7bab0b`.
  It includes the complete pinned glibc `gconv` tree, complete `C.utf8`
  locale tree, exact `locale.alias`, exact OpenSSL configuration, and the
  required soname links and target DSOs. The expected `gconv-modules.cache`,
  `locale-archive`, and `python313.zip` negative paths were absent at source
  observation. The combined uniquely sealed, non-authorizing bundle is now
  exactly 4,575 entries, 171,833,618 regular bytes, and 173,499,779 encoded
  bytes, with manifest SHA-256
  `1a176afff9196463367f3201f6e012ac874937a788abb325d9297ef890cd5edf`
  and bundle SHA-256
  `ff46c1cc615659888aeb9c01ad52aef00b45c595d87491646c00454cbb2a858c`.
  It still returns `execution_authority=False` and has no launch caller.
- Exact reviewed hashes for the native checkpoint are
  `41cc5eb35b329a78931968458065ae87072c954680a2886b3d5cc05a54e48fdf`
  for `run_local_staging_acceptance.py`,
  `74f60159769d02acd362680a48006d21a48fb2a72f19b0097d7737f71031a709`
  for focused tests,
  `e35cfcc49ad5d854472cfa5d11662b6c45e0c9690af090014469aa95d59ddb20`
  for `run_tests.py`, and `54134cfc824221be20ead21ad91cd077eab2ffe8f90470fae523229bc460dded`
  / `7b944e22e8408a566034045bd93d8458df95fed59a61e262b13329fb8477c460`
  for the persistent/supplier floor guards. Focused acceptance passed 41/41;
  floor modules passed 12/12; discovery is exactly 1,505 with local floor 41;
  `py_compile` and `git diff --check` pass. A live read-only bundle build
  reproduced every exact count/hash above, peaked at 1,049,508 KiB RSS, and
  returned the file-descriptor and Docker-resource inventories to baseline.
  Attributable read-only reviews by `materialization_security_review`,
  `materialization_test_review`, and `materialization_final_review` verified
  this exact commit/tree and reported no remaining P0/P1/P2 in the stated
  non-authorizing boundary.
- That review does not grant projection or launch authority. A private
  read-only projection must still suppress or bind ambient loader cache,
  preload and hwcaps candidates, locale/NSS/resolver/TLS/zoneinfo lookup
  surfaces, and exact environment selection. The credential-bearing runtime
  graph also still lacks pinned Git, Node, and Chromium/helper closures. Those
  are mandatory gates before actual browser execution; the immediate next
  checkpoint is a credential-free guardian/private-projection sentinel gate.
- Integrated Task 9 remains **NOT RUN**. No credential has been released and
  no gateway, worker, Chromium confirmation, Backup V2, APPLY, DRAFT/packet,
  private research replay, restart/restore, or combined-cgroup acceptance has
  been claimed. The immediate implementation boundary is to turn the retained
  exact runtime/dependency/source bytes into a private immutable execution
  projection, atomically create the contained process generation before any
  capability release, and first prove the release boundary with fabricated
  sentinels. Operational status remains **INTEGRATED ACCEPTANCE BLOCKED**.

### 2026-10-05 Option-B / registered-clock continuation checkpoint

- The owner approved Option B for Task-9 LOCAL acceptance and the
  registered-observation clock correction. This supersedes only the earlier
  requirement that the Task-9 browser upload the registered synthetic price
  fixture. The fixed stopped-service operator may create only the exact
  unapproved `VALIDATED` candidate; browser CONFIRM, Backup V2, APPLY,
  selection, review, DRAFT generation, packet creation, and downloads remain
  untransferred browser/operator authorities. No generic staging upload route,
  direct CURRENT seed, post-APPLY seed, Railway deployment, external database,
  Shopify action, or production authority was added.
- The exact latest clean source checkpoint is
  `06a0339a053f278cb35193eca8a1032a6905ee37`, tree
  `0862a9f8eee1c10dc42cd2ba5392cec2df96cbf3`, on the sole-writer branch
  `codex/railway-staging-delivery`. Its relevant ancestry is: Option-B operator
  `5379753`, registered clock `453bb9d`, focused checkpoint `68fd497`, staging
  browser gate `8669018`, accepted-release materializer `f9cd28f`, local Docker
  materializer lifecycle `f31e425`, and isolated browser-worker protocol
  `1457f2d`, bounded browser-worker transport `13bedcc`, exact process
  preflight `74237f2`, inert pinned worker launch specification `63484e7`, and
  bounded containment text evidence `8218413`, exact non-authorizing
  browser-Python runtime-source observation `b07f70b`, and exact frozen-image
  dependency-source observation `06a0339`. This handoff update is
  a documentation-only child of that source checkpoint. The tracked staging
  remote remains behind this local branch. Nothing in this continuation has
  been pushed or attached
  to a new PR; publication remains blocked on the applicable independent-review
  gate.
- The stopped-service price operator is fixed-input and fixed-target. It
  verifies the registered 1,590-byte CSV and source/declaration identities,
  performs full staging-target attestation inside the deciding transaction,
  holds the database lifecycle exclusion, runs the real normalization and
  validation path, publishes immutable raw evidence once, and proves all
  non-staging database/storage projections unchanged. Exact replay is
  read-only/idempotent; missing/tampered raw state, policy/declaration/catalog/
  role/storage drift, live-service exclusion, wrong lock identity, ambiguous
  uncommitted outcome, and advanced commercial state fail closed. Browser
  confirmation and APPLY re-read operator raw evidence through the strict
  fixed key/hash/size/UID/GID/mode/nlink/inode contract. The focused operator
  module passed 16/16 against real PostgreSQL where behavior depends on it;
  its runner/floor/storage slice passed 14/14.
- Declared synthetic list/detail/confirmation now derive temporal status from
  the exact registered observation instant and policy timezone/boundary while
  leaving generic price-book host-clock behavior unchanged. Durable and
  operational states are separately machine-addressable; declaration or
  policy drift and confirmation/APPLY replay drift fail closed. Focused proof
  covers two host-date outcomes, mixed declared/generic lists, pre-confirm
  `VALIDATED`, post-confirm `VERIFIED_FUTURE`, API conflict behavior, and the
  preserved no-upload staging surface. Focused validation passed the real
  PostgreSQL replacement module 14/14, legacy price-book module 42/42,
  local-access/composition/gateway slice 74/74, and operator module 16/16.
- The tracked staging browser confirmation phase consumes the exact validated
  operator proof, authenticates through the real staging gateway, proves
  registered-observation `VALIDATED -> VERIFIED_FUTURE`, compares exact CURRENT
  and candidate tiers, binds the submitted confirmation body to the reviewed
  preview, downloads and hashes the registered raw source, and destroys the
  authenticated page before writing aggregate proof. Its CDP contract pins
  source/driver/Node/Chromium/TLS identities, guards the exact Chromium target
  inventory and request ledger, blocks external network paths, and retains no
  cookie, CSRF value, passphrase, raw download, or DOM. Focused browser tests
  passed 6/6; independent live Chromium-152 target/teardown probes passed.
  This is source/probe evidence only: no real gateway browser confirmation is
  claimed yet.
- The one-shot accepted-research materializer is now in the frozen image
  `sha256:64b2f821aaa12b2c4297f4d28e4f112d98698f204716f36ac81500974ebc0a6f`
  built from clean `f9cd28f` / tree `2c7efd855001bbbe4a70defe07b6684e8c2d60a2`.
  It publishes the exact accepted 77-record release atomically to the durable
  volume, validates crash/replay states, restores `/data` metadata, removes
  transfer state, and performs the final parent-directory durability barrier
  on every successful path. The local lifecycle pins the direct Docker 27.5.1
  CLI bytes, daemon/runtime projection, full image/layer/config identity,
  explicitly created labeled volume, exact read-only/no-network/capability/
  resource/mount envelope, clean exit timestamps, replay without ingress, and
  owned cleanup. Materializer tests passed 9/9; the lifecycle module passed
  14/14, including public-only real-Docker create/inspect/remove and expected
  empty-release failure/cleanup probes. No private release payload was mounted
  or materialized in these probes.
- The next launcher layer is deliberately still non-executable. Its
  browser-worker protocol uses bounded canonical request/READY/RESULT frames,
  exact credential-free operator/browser proof schemas, parent-observed source,
  Python/module/driver/Node/Chromium PID+start-time/preflight attestation before
  any credential release, exact READY digest binding in RESULT, and four
  distinct blocking directional anonymous pipes with CLOEXEC. Named FIFOs,
  descriptor aliases, wrong directions, nonblocking pipes, oversized/noncanonical
  descriptors, nested credential fields, mutable frame races, and forged
  identities refuse. Its transport now performs deadline-bound fragmented
  frame I/O, exact EOF handling, one-shot descriptor closure, and 43-byte
  secret transfer with cleanup on ordinary errors and cancellation. The new
  point-in-time process preflight pins the direct CPython ELF and pidfd/start
  identity, then binds the exact initial command line, inherited exec-time
  environment bytes, UID/GID/groups, seccomp/no-new-privileges state, session,
  cwd device/inode, executable inode, and complete descriptor inventory. Each
  descriptor is bound by number, target, device/inode, mount, position, full
  status flags, and CLOEXEC; live regressions prove same-path cwd/file
  replacement, offset drift, nonblocking mode, extra environment/FD state,
  stopped state, PID reuse, and stale pidfd ownership refuse. `/proc/PID/environ`
  proves only the initial inherited environment image, not later libc/Python
  mutations; a future worker must self-attest its live environment before
  READY. The supervisor now separately pins the exact 664-byte stdlib-only
  worker source, copies it into a linkless mode-0400 memfd sealed against
  writes/growth/shrinkage/further seal changes, and constructs the only
  permitted held-FD argv/environment/cwd/pass-FD projection. Both entry points
  remain inert: production adds no subprocess, frame, READY, or credential
  path, and `main()` still rejects the hidden mode silently. The next pure
  evidence layer now parses only bounded canonical unified-cgroup membership,
  `NSpid`, `cgroup.events`, `cgroup.procs`, and `cgroup.threads` bytes and
  normalizes the intended outer-PID / inner-PID-1 init plus outer-PID /
  inner-PID-2 worker snapshot. It has no filesystem, cgroup, process, frame, or
  credential side effect and explicitly does not prove pidfd/start binding,
  namespace inodes, descendant absence, self-freeze, launch history, or release
  authority. The next inert checkpoint now observes the eight exact direct-
  CPython startup records and the complete named stdlib source tree through
  bounded, no-follow descriptor reads with before/after absolute and dirfd-
  relative identity checks. Its domain-separated manifests are
  `5f0b49198f006b36808508d976d2b9e35410839e0f34700a208877d815b10934`
  for the startup set and
  `91e877d25cd89b60c1125fbaca143c88ef9d7a06c019ab86de658d9f9f4e4600`
  for 3,251 stdlib entries (3,137 files, 113 directories, one symlink,
  102,170,195 regular bytes); the higher-priority `python313.zip` is absent.
  Every opened file/directory and symlink/absence parent contributes mount
  evidence. The current source correctly reports writable and returns
  `execution_authority=False`; the observer is private, has no production
  caller, and cannot spawn, write a frame, or release a credential. Loader
  preload/hwcaps, locale/gconv, negative interpreter lookup candidates, the
  native-extension DSO closure, and a private immutable mount projection
  remain deliberately outside execution authority. A separate private source
  observer now covers the third-party tree described below. The focused module
  plus exact discovery-floor checks pass 34/34, with module floor 32 and global
  discovery floor 1,496; the real held-FD inert probe exits 2 with empty output,
  repeated runtime observations leak no descriptors, and AST parsing and
  `git diff --check` pass.
- The frozen-image dependency observer now binds held, no-follow observations
  of `uv.lock`, `pyproject.toml`, and `Dockerfile` before and after extraction,
  reattests the exact public image and Docker 27.5.1 runtime, creates a labeled
  read-only/no-network container that must remain in Docker's `created` state,
  and streams only `/opt/buffalo-venv/lib/python3.13/site-packages` through
  bounded `docker container cp`. It never starts or execs the container and
  removes it before parsing or returning. An exact post-destroy Docker event
  witness requires only `create -> archive-path -> destroy` for the full
  container/image/name/label identity and rejects any `start`, `die`, `exec`,
  missing, reordered, evicted, or foreign event before archive parsing.
  The source tree is exactly 836 entries (729 files, 107 directories,
  31,731,853 regular bytes); the selected closure is exactly 833 entries
  (726 files, 107 directories, 31,726,568 regular bytes), 23 Linux
  distributions, and 731 RECORD rows, with manifest SHA-256
  `3c20c381aacf01fd0de297286ce26aad1a2a13d538a0dcbc8eca8d30e81e22a3`.
  The observer requires but excludes the exact `_virtualenv.pth`,
  `_virtualenv.py`, and `buffalo-procurement-os.pth` source extras so no
  executable/path-injecting `.pth` state enters the selected closure. Strict
  METADATA/RECORD ownership, canonical hashes/sizes, tar physical and semantic
  bounds, no special/link members, no ambient `.pythonlibs`, and double source
  bracketing fail closed. Two fresh public-only real-Docker observations matched
  every count/hash and left no container residue. The authoritative wrapper
  then discovered, executed, and passed exactly 1,496/1,496 tests with zero
  failures, errors, skips, expected failures, or unexpected successes. Final
  independent review found no P0/P1. One bounded P2 cleanup/availability limit
  remains: after a timed-out or errored Docker create, five name-reconciliation
  polls cover only about 200 ms; a daemon commit becoming visible later could
  leave a dormant, never-started constrained container. That path cannot return
  an observation or reach archive parsing, process launch, READY, or credential
  release. The observer remains private, unexported, has no production caller,
  and always returns `execution_authority=False`.
- Integrated Task-9 acceptance is **not complete**. There is still no executed
  isolated worker, private clean source/dependency snapshot, local TLS/NSS
  composition, real root/Tini gateway run, Backup V2/APPLY, derived
  2-DRAFT/3-line/14-member `$282 + $7 = $289` result, corrected private research
  replay/concurrency/idle/crash/restart proof, or final RSS/cgroup/OOM/cleanup
  evidence. The exact next authorized implementation boundary is the
  remaining code-owned worker runtime/containment layer. The point-in-time
  runtime/dependency observers are not runtime authority: the exact loader,
  shared-library, stdlib, and now-observed 23-distribution source trees must be
  materialized into a private immutable projection; native extension DSOs and
  unresolved loader/locale lookup surfaces must be pinned or masked, and the
  absent high-priority stdlib zip must remain absent. Ambient `.pythonlibs`
  remains prohibited. The
  launcher must then establish an atomic startup barrier plus cgroup/PID/
  mount-namespace containment and childlessness, and have the worker
  self-attest all live state before READY. Ordinary spawn-then-cgroup-attach is
  prohibited. Only that completed gate may release the 43-byte owner
  passphrase through the dedicated pipe. The subsequent real
  replay must recheck memory immediately, use the frozen image/owned volume,
  preserve private inputs read-only, and stop on any failed gate. Qualified,
  attributable independent review remains unavailable, so operational status
  stays **REVIEW BLOCKED** and Railway deployment remains prohibited.

### Railway staging delivery — TASKS 6–8 SOURCE/IMAGE CHECKPOINT PASS / TASK 9 OPTION-B+CLOCK FOCUSED PASS / INTEGRATED ACCEPTANCE AND QUALIFIED REVIEW BLOCKED

- Work is on the sole-writer branch `codex/railway-staging-delivery`. The exact
  clean source candidate is
  `8b04e97b2c1f493b9ec02d9dcdf8db3156a2b9e4`, tree
  `bc6018c38f1985f9bdfc77163bfa573631ba6f7c`, with parent
  `dbee3fd24fa6a75c32f3135e1b113ede9c1fff3f`. It was checked out detached and
  clean for both no-cache builds. This handoff is a documentation-only child
  of that source candidate; code/image evidence below remains bound to the
  source commit and tree, not the documentation commit. No Railway mutation,
  domain creation, external database access, Shopify action, supplier contact,
  purchase, PO release, or real operational action occurred. The tracked
  remote remains at `bfcd2bc8f0da5c33b1f63bae59737ad19057a3dc`; this checkpoint
  has not been pushed and no PR was created.
- The Task 6 staging-only database transition is complete without rewriting
  migrations 001–016 or their accepted identities. The source-defined
  predecessor and successor remain
  `59ebe68a203511cb54d2d02d7c73ef44cb1ee3887f2c85effbaa08f7276cceda`
  and
  `0690b5c784b48b1bb82fc7022bc7695d8eb5195f8da0edd90a5437a2bb1089fc`;
  runtime attestation remains
  `517843a848fd07e5fc62b9713279a8bcfc52a782890aee68c7d900dd3600d77a`.
  Every fresh staging write/recovery connection now obtains full target
  attestation, and each deciding SERIALIZABLE attempt rechecks the exact
  effective PostgreSQL safety tuple before recovery reads or DML. The latter
  is explicitly staging-only; an actual legacy loopback retry regression
  proves no staging GUC/prepared-transaction query leaks into legacy behavior.
- Task 7 now has a real one-shot operator transfer contract rather than a dump
  listing surrogate. A clean, exact-name development-v2 source exports from a
  held verified PostgreSQL snapshot; a canonical manifest binds source
  commit/tree, physical source-cluster identity, source catalog
  `f23bc0543bbb8562957ae10a4da29ac9efc8e35a58ef6b376aeb3610fba923ba`,
  sequence ownership
  `2c7bfae88dfabb23b27087a1b1fcd9e386575f9a0d16fb9f115f3bc169527e9e`,
  exact source state, and the 842-record semantic TOC digest
  `bce860227495cf55374016878274436ae1412b5ca15a14508315df7c4651472e`.
  Restore prepares a new dedicated target, authenticates distinct initializer,
  provisioner, and runtime SCRAM credentials supplied through inherited file
  descriptors, fences concurrent access, restores the already-staged exact
  dump inode through a generated use-list, verifies the restored predecessor
  before invoking restored routines, installs dynamic transfer provenance,
  transitions to the unchanged successor, and reattests both restricted
  roles. Partial or ambiguous mutation is discard-only; no reset/repair
  fallback exists.
- The transfer/source/runtime envelope is fail closed over database creation
  properties, role topology, core system view/routine definitions and ACLs,
  parameter privileges, app/global semantic objects, hidden schemas,
  sequences, function/class/column physical semantics, dangerous effective
  GUCs, prepared transactions, and transfer-manifest provenance. Real tests use
  two distinct PostgreSQL 16 cluster system identifiers and SCRAM HBA rules;
  missing, wrong, and cross-role passwords fail. A restricted runtime completes
  the reviewed Backup V2 price APPLY/retry and downstream selected-price
  DRAFT/packet path while unauthorized target drift fails before mutation.
- Gateway/worker integration now reattests the exact target on API, health, and
  every internal write/reconnect boundary; readiness is coarse and
  source-bound; request logs are fixed-schema, bounded, payload-free, and use
  the same request ID as the signed worker assertion. Railway's exact
  `healthcheck.railway.app` host is accepted only for `GET /health`. The root
  process remains the only public listener and drops the fixed gateway,
  synthetic, and research identities with exact group, FD, environment,
  runtime-root, socket, pgpass, signal, and cleanup contracts.
- Task 8 source artifacts are present and statically exact: pinned Dockerfile
  frontend/Python/uv digests, literal Debian snapshot and exact `git`/`tini`
  versions with build-time verification, frozen lock install, repo-shaped
  `/app`, isolated `python -I` import path, root+tini exec entrypoint, and no
  `CMD`, `VOLUME`, `EXPOSE`, Node, uv, shell wrapper, migration, restore, seed,
  or research replay at ordinary startup. `railway.json` explicitly clears
  start/predeploy/cron/multiregion overrides, requires one replica and `/data`,
  uses `/health`, 120-second draining, no overlap, and the reviewed
  5-GiB-minus-page memory limit. The three tracked CSV authority files copied
  into `/app` are hash-pinned public application dependencies—not private
  transfer members—so the accepted private closure remains exactly 77 records
  / 1,031,003,702 bytes.
- The exact clean source candidate built successfully for `linux/amd64` with
  `--pull --no-cache`. The inspected image is
  `sha256:8e48208190fea4fd1487cba535735ac03a8339312774a91cb262162a285ab19c`.
  Its OCI config is root `0:0`, workdir `/app`, `SIGTERM`, null `Cmd`, no
  volumes or exposed ports, and the exact exec-form Tini/root-bootstrap
  entrypoint. Runtime inspection proved the fixed UID/GID/group memberships,
  nologin accounts, root-owned non-worker-writable application/venv files,
  `python -I` resolution from `/app/procurement/src`, exact `git 2.39.5` and
  `tini 0.19.0`, absence of uv/Node/npm/pnpm/curl/psql, and the three exact
  public-authority CSV hashes. Both missing-authority root startup and non-root
  startup failed with exit 1 and only `Buffalo staging bootstrap failed`.
  Across all 16 image layers, the `/app` payload contains no tests, tools,
  docs, Git metadata, archives/dumps/bundles, or known private-source path
  markers; history contains no credential/private-source assignment.
- A second clean `--pull --no-cache` build produced OCI image
  `sha256:1c7d60885e399f67174fc490fd86577f761a9cf9b8df0e8e88bdb06874375720`.
  The raw image IDs differ because build/runtime-generated apt/dpkg logs,
  `ldconfig` cache, hostname, and hosts bytes are volatile. After excluding
  only those six documented files, both 9,988-object / 7,732-regular-file
  filesystems have the identical normalized manifest SHA-256
  `986029114b256fef2cbdee922db1568c0bc9218cfcd3e598e6c61b8e78b90250`;
  both OCI `Config` objects hash to
  `0b11bfbde4dc1d244be2d93de8eda7166940168ff623f52e59fd1af155844bf7`.
  This proves normalized content/config reproducibility, not byte-identical
  OCI-image reproducibility.
- Final current-tree validation is green: authoritative discovery and execution
  **1,430/1,430** in 1,178.910 seconds with zero failures, errors, skips,
  expected failures, or unexpected successes; startup **10/10**; staging
  database **23/23**; two-cluster transfer **18/18**; directly affected unit
  contracts **176/176**; container source contract **12/12**; and the corrected
  concurrent first-apply race **10/10**. A separate read-only same-model review
  reproduced that race **6/6**, confirmed the fix is fixture-only, and found no
  production behavior change. Python compilation, `docker build --check`, JSON
  parsing, source hashes, runner registration/floors, and `git diff --check`
  pass. Multiple independent same-model security/implementation reviews found
  no remaining concrete P0/P1 in the database, transfer, reconnect, core
  privilege, or container-source scopes. This still does not substitute for
  the governance-required attributable qualified independent reviewer, so the
  operational status remains **REVIEW BLOCKED**.
- A post-freeze completion audit found additional gates that the source/image
  checkpoint does not satisfy. Task 2 still lacks the accepted operator
  command that generates the one-time owner passphrase and Argon2id verifier,
  writes the raw passphrase only to a fresh private 0700 handoff directory in a
  0600 file, and supports the explicit receipt/removal lifecycle. Task 8 still
  lacks a successful run of the exact image across root/Tini, gateway, both
  worker identities, PostgreSQL, UDS/FD/
  environment boundaries, signal handling, and cleanup; the 12 container tests
  are static source-contract checks. Task 9 remains missing, and Task 10 still
  lacks integrated acceptance and attributable qualified review. These are
  completion blockers, not evidence that the current source/image checkpoint
  is a deployment-ready service.
- Fresh public/local checks after the freeze passed: prerequisites found Python
  3.13.11, PostgreSQL 16.9 tools, Chromium 152, Node 24.13, and uv 0.12.3;
  container-source/auth/config/gateway/internal-assertion/worker-transport
  contracts passed **109/109**; synthetic/research lifecycle, process,
  transfer, readiness, and resource contracts passed **259/259**; `uv lock
  --check`, shell syntax, `railway.json` parsing, `docker build --check`, clean
  generated tree, and Git diff checks passed. These remain modeled/static
  evidence, not a substitute for the live container/research gates.
- One fresh disposable legacy-loopback Chromium run was attempted once and
  stopped on a deterministic declared-price temporal/presentation defect
  before Backup V2, APPLY, or downstream purchasing. The database was correctly
  and durably `VERIFIED_FUTURE`, retained four future price rows, and the HTML
  renderer emitted the guarded APPLY form. The accepted declared-price
  contract binds list/detail temporal status to the registered observation
  instant, but the generic price-book projection still used host
  `clock_timestamp()`. On
  2026-10-05 it therefore exposed only `TEMPORAL_BLOCKED` for the fixed
  2026-10-01 fixture, while selecting the APPLY form from the durable state and
  omitting the browser-required `VERIFIED_FUTURE` label. No retry, host-time
  override, or assertion weakening occurred; no `$289` browser success is
  claimed. The owned disposable tree, including its synthetic secret files,
  was removed after diagnosis.
- At the captured resource-preflight snapshot, a private research replay was
  not permitted: the root cgroup reported 6,218,330,112 of 8,589,934,592 bytes
  in use (only 2,371,604,480 bytes of cgroup headroom), with zero OOM/OOM-kill
  counters. The available headroom was below even the smallest accepted full
  replay cgroup peak of 3,865,370,624 bytes, before any safety margin. It must
  be measured again immediately before any authorized replay; this failed
  snapshot is not permission to retry blindly or weaken the limit.
- At checkpoint `e9f82cd`, Task 9 was not yet authorized or proven. The earlier
  accepted V2 contract says
  the authenticated browser must create the price upload, confirmation, and
  backup-bound APPLY; the later Railway contract excludes bulk upload while
  still requiring the canonical `$289` browser result, but never authorizes a
  replacement pre-stage action. Governance forbids silently changing that
  pricing-lifecycle evidence. Owner choice is required among: (A) an
  authenticated no-file browser action for the exact registered fixture; (B)
  the recommended stopped-service operator that accepts no arbitrary path or
  bytes and may create only the exact hash-pinned `VALIDATED` candidate, after
  which the browser still confirms, backup-binds/APPLYs, maps, selects,
  reviews, and builds DRAFTs/packet; or (C) an explicitly accepted split proof
  frozen at `VALIDATED`. Direct CURRENT seeding or a post-APPLY fixture remains
  forbidden. While that decision remained open, the real root container/browser `$289`,
  corrected research replay/concurrency/idle/crash/restart, RSS/cgroup/OOM,
  and exhaustive cleanup acceptance cannot honestly be claimed.
- On 2026-10-05 the owner approved Option B and the registered-observation clock
  correction for Task 9 LOCAL acceptance. The exact amendment is recorded in
  `docs/superpowers/specs/2026-10-05-local-staging-price-bridge-amendment.md`;
  the proof is named **operator-staged input, browser-approved workflow**.
  The stopped-service operator is implemented at checkpoint
  `53797530732c564b3e1a86daf67c5a96030f33ca`. It accepts no caller-selected
  price bytes or path, requires the exact stopped-service lifecycle exclusion,
  full staging target attestation, restricted synthetic identity, immutable
  source/storage evidence, and can create only the registered hash-pinned
  `VALIDATED` candidate. Focused validation passed **16/16**, including real
  PostgreSQL wrong-target/role/catalog/declaration/storage refusals, zero-effect
  failures, post-commit ambiguity recovery through a fresh observer, immutable
  raw-file checks, exact replay, browser confirmation, and advanced-state
  refusal. Independent same-model security and test reviews found no remaining
  concrete P0/P1 in this operator boundary.
- The registered-observation correction is implemented at checkpoint
  `453bb9d1aeb6014745b4a76d82b6191abe15d660`, tree
  `12e608a69cc66e8a55c6f127e6ed1909982c6dfd`. Declared list, detail, and
  confirmation derive temporal state from the exact registered observation;
  APPLY remains bound to the registered application instant; generic/legacy
  price-book projections retain their host-clock behavior. Registration or
  policy drift fails closed, including idempotent confirmation/APPLY replay,
  and the UI exposes durable and evaluated status separately while suppressing
  bulk-upload controls in staging. Focused validation passed the real
  PostgreSQL replacement module **14/14**, legacy price-book module **42/42**,
  local-access/composition/gateway slice **74/74**, and the operator module
  **16/16**. Compilation and Git diff checks passed; independent same-model
  clock/security reviews found no remaining concrete P0/P1.
- These checkpoints are local only. A non-force push to
  `origin/codex/railway-staging-delivery` was attempted and failed before any
  remote mutation because this environment has neither a verified SSH host
  path/forwarded SSH agent nor authenticated GitHub CLI state. No publication,
  PR, deployment, domain, Railway data transfer, or operational purchasing is
  claimed.
- Exact next boundary: execute the integrated stopped-service stage -> real
  browser confirmation -> Backup V2 -> restart -> browser APPLY and downstream
  mapping/selection/review/DRAFT/packet proof for `$282 + $7 = $289`; then the
  corrected private research replay/concurrency/idle/crash/restart,
  RSS/cgroup/OOM, persistence and exhaustive-cleanup gates. Afterward run the
  authoritative suite, obtain attributable qualified independent review, and
  publish when authenticated authority is available. `REVIEW BLOCKED` remains
  in force until that evidence and review exist. Deployment remains out of
  scope.

### Staging database Backup V2 and exact startup binding — LOCAL CHECKPOINT PASS / INITIAL TRANSFER-RESTORE PENDING

- The recoverable local checkpoint is
  `91a0530e2888497dd48674fbea0754f92dcd2438`, tree
  `2a1191861c7999a185d30fa5a31ba684f322ee9b`, on the sole-writer branch
  `codex/railway-staging-delivery`. The worktree was clean immediately after
  the commit. This is a WIP checkpoint, not a deployment candidate, and it has
  not yet been published during this continuation.
- Migration 017 now includes the staging-only, hash/facts-only Backup V2 state
  facade. The exact transition identities are: SQL/source SHA-256
  `a883c6048f94580e6a83b67e0d4f14b54de1158fa595d4c3c464afc0a25da359`,
  156 permission records / 46 routine signatures with matrix SHA-256
  `14c6d54c55b51b6b1dd42ff67645318411d3cbabc3cbe415c070e7cefc51f289`,
  global successor
  `0690b5c784b48b1bb82fc7022bc7695d8eb5195f8da0edd90a5437a2bb1089fc`,
  runtime attestation
  `517843a848fd07e5fc62b9713279a8bcfc52a782890aee68c7d900dd3600d77a`,
  and Backup V2 release identity
  `bee94df327bcfe2f761fae59ea4bc843a5cd9b43f5f08267f52437ebb0f21cf1`.
  Independently initialized PostgreSQL 16 fixtures reproduced the global and
  scoped successor identities; the scoped 014/015/016 successors remained
  `7200d33604f1c4e6273a266eee403063c57c06e6f5a642835fd279d55b4a3dd4`,
  `bf3df233d9e3cc5f757076f755890cdfefca5eee5b8acecac208cc4eef27a61a`,
  and `17605263963002022223a06b7e7a32ce6838eeb3f1e714098406b43c9f5bcc30`
  respectively.
- The operator-only Backup V2 producer now captures an actual PG16 custom dump,
  a database-derived storage allowlist, complete relation/sequence evidence,
  exact pre-APPLY price scope, clean source commit/tree, and the staging release
  identity. It uses pre-opened 0600 output, trusted PG16 tools, exact private
  directories, no credential in argv/manifest/output, bounded hashing, and
  exact-inode cleanup. The runtime verifies the same bytes through the
  least-privilege facade; a post-preflight global-ACL drift is re-attested and
  refused inside every deciding SERIALIZABLE APPLY attempt before mutation.
  A real restricted runtime APPLY/replay and downstream DRAFT/packet consumed
  the applied `$30.00` case tier and produced six cases / `$180.00`, with no
  release or Shopify authority.
- Portable startup can remain unbound, in which case price APPLY fails closed.
  When selected, root accepts only one exact backup label, caller-pinned
  manifest digest, and source tree; resolves a fixed persistent
  `synthetic-recovery/backups` path; verifies the current source in a bounded
  credential-free subprocess running as UID/GID 1102/1202 with no supplementary
  groups; and derives five immutable values visible only to the synthetic
  worker. Gateway and research receive none. Persistent recovery bytes are
  excluded from bootstrap cleanup.
- Exact current discovery is **1,388/1,388** across the registered inventory,
  with no registration/minimum errors. The four directly affected modules
  passed **67/67** (15 Backup V2, 15 staging database including real PG16, 25
  bootstrap, 12 composition); the real APPLY/retry test was independently
  rerun and passed. Compilation, `git diff --check`, and the bounded credential
  scan passed. Read-only same-model review found no remaining concrete P0/P1 in
  this slice and independently passed the 52 backup/bootstrap/composition plus
  33 runner/conformance tests. This is not the authoritative full-suite result
  or qualified external review.
- Task 7 initial transfer remains open and is separate from this pre-APPLY
  recovery artifact. `pg_restore --list` accepts a deliberately truncated
  custom archive, so list validation is not a restore proof. Required next is
  a private source-manifest/custom-dump workflow, restore into a physically
  distinct empty PG16 target, exact post-restore fixture/state comparison, then
  the existing bootstrap/provision/runtime attestations. Actual root/container
  UID traversal, PID 1/cgroup, browser, restart, resource, full-suite, startup,
  and qualified external-review gates also remain open. No external database,
  deployment, Shopify, or purchasing action occurred.

### Root staging service bootstrap — LOCAL COMPOSITION PASS / ACTUAL-PROCESS AND CONTAINER ACCEPTANCE PENDING

- The exact local code checkpoint is
  `52a6d2973788981cf0a891b3c68599fad2ae906f`, tree
  `d7d473a026236a18508d20addb91b732565f4a90`, on the sole-writer branch
  `codex/railway-staging-delivery`. The material bootstrap commit is
  `8a7de04f82a7492598f93bc5df7a3a71a3b17ffb`; the current child bounds every
  activation-test frame read and removes a cancellation-before-READY race.
  The remote WIP branch remains at
  `bfcd2bc8f0da5c33b1f63bae59737ad19057a3dc`, so this local branch is eight
  commits ahead and this checkpoint is not published, deployable, or accepted.
- The new root-only composition validates the exact root/gateway/synthetic/
  research accounts, protected socket groups, ephemeral runtime layout,
  persistent volume layout, fixed child commands, inherited descriptors, and
  per-role environments. It selects a purpose-named credential-free synthetic
  database URL and password from the root input boundary, converts the password
  to one exact synthetic-owned `0600` pgpass record, removes the password from
  the root environment before any child launch, and never places database
  authority in gateway or research environments.
- Startup now launches the gateway first, waits for a fresh domain-separated
  HMAC proof bound to the exact gateway PID, starts the bounded research
  lifecycle/control plane without starting a research worker, launches the
  synthetic worker, and waits for its generation/PID/database-attestation
  proof before COMMIT and before opening the research start gate. Ordinary
  startup performs no migration, seed, restore, deployment, research start,
  Shopify action, purchase, or PO release.
- Lifecycle cleanup is fail closed and best effort across every stage. Repeated
  signals remain handled through teardown; ambiguous activation state forces
  gateway-first terminal cleanup; partially started research threads are
  stopped or their runtime resources are retained; pgpass, management key, and
  socket paths are registered at creation and removed only after exact
  inode/type/owner/mode proof. Persistent synthetic state and the accepted
  private research release are never cleanup targets.
- Exact current focused validation passed **209/209** tests. The activation
  module also passed 50 consecutive bounded invocations (**1,100** individual
  test executions) after the stale pre-fix process was identified by start
  time, terminated, and replaced by the race-free test. Current discovery is
  exactly **1,365** tests across 82 registered modules, equal to the encoded
  floor. Python compilation and `git diff --check` passed. Independent
  same-model read-only review reproduced the earlier lifecycle/credential/
  activation findings, verified their repairs with **136/136** affected tests,
  and found no remaining concrete P0/P1 in the unit-level bootstrap paths.
  This is not the authoritative full suite or qualified external review.
- Remaining acceptance work is material: prove physical runtime/volume mount
  separation and one replica from deployment evidence; run the real root
  composition across distinct UIDs and inspect child `/proc` environment and
  descriptors; prove PID 1, cgroup, abrupt-death, PostgreSQL, browser, restart,
  and resource behavior in the final container; add the authenticated coarse
  readiness/source-identity view and sanitized request logs; and supply source
  Railway/container configuration. Before that acceptance, the database path
  still needs staging-compatible Backup V2 authority, the declared price
  APPLY, private transfer/restore proof, and independently reproduced successor
  identities. The next implementation boundary is that Backup V2/database
  work; no deployment or external mutation is authorized.

### Synthetic worker database readiness — LOCAL PRIMITIVE PASS / ROOT COMPOSITION RECORDED ABOVE

- The exact local code checkpoint is
  `1c908d2f910d2fc99fa5344f635a6778670c808a`, tree
  `2f8846c561ad141df25e6e62cb4e506d18ff7e36`, on the sole-writer branch
  `codex/railway-staging-delivery`. It is an additive child of the verified
  staging-database milestone and is not published, deployable, or accepted as
  a service candidate.
- Synthetic launch now receives a fresh anonymous readiness pipe and a
  role-specific, HMAC-authenticated terminal proof bound to worker role, key
  generation, PID/start ticks/process group/session, and the exact pinned
  staging database attestation identity. Research V1 wire bytes remain pinned
  and synthetic/research proofs cannot cross roles.
- The synthetic child starts Uvicorn but cannot prove `READY` until a real
  `buffalo_synthetic_runtime` connection passes the complete database
  attestation in one bounded `REPEATABLE READ READ ONLY` transaction. The
  connection uses explicit `passfile=`, a five-second connect timeout,
  ten-second statement timeout, two-second lock timeout, and 15-second
  idle-in-transaction timeout. Shutdown/cancellation, database, integrity,
  resource, OOM, and activation failures remain sanitized and never emit
  `READY`.
- Remote staging additionally pins the only accepted PostgreSQL private host
  to the source-defined `postgres.railway.internal`; changing both the
  credential-free URL and its expected-host environment value to another
  `*.railway.internal` name is refused even when the separately pinned
  PostgreSQL service ID is left unchanged. Owned local acceptance remains
  limited to the exact loopback host and declared local port.
- The private pgpass boundary now requires one absolute role-local path below
  the synthetic 0700 runtime root, no symlink, a regular single-link 0600 file
  owned by the exact synthetic UID/GID, stable inode and size, and exactly one
  well-formed record for the reviewed host/port/database and
  `buffalo_synthetic_runtime`. Wildcards, extra records, owner/provisioner
  users, blank credentials, path escape, and mode drift fail closed. Gateway
  and research environment contracts still contain no database credential.
- Supervisor APIs refuse generic synthetic start/commit/stop bypasses. The
  exact generation must produce signed `READY` before COMMIT. Missing,
  malformed, wrong-generation, stale-process, failed, timed-out, or
  READY-to-COMMIT-raced attempts are disabled and reaped with their keys.
  Ambiguous DISABLE state forces gateway-first terminal shutdown before worker
  or key cleanup, including initial-launch and crash paths. Signals interrupt
  the bounded readiness wait without waiting for its deadline.
- Exact checkpoint validation passed **146/146** focused tests. The full
  discovery inventory is exactly **1,336** tests, equal to the registered
  floor, with no missing, deficient, or unregistered module. Python
  compilation and `git diff --check` passed. The bounded changed-file
  credential scan found only two deliberate `:x@` negative URL fixtures; no
  credential, private key, token, payload, dump, or evidence bundle was added.
  A separate same-model read-only review first identified the paired
  URL/expected-host substitution defect above. The source pin and its negative
  regression then passed **29/29** affected contract/process/composition
  tests, `git diff --check`, and reviewer reproduction (reviewed host accepted,
  unrelated clone refused). The reviewer found no further concrete P0/P1
  defect in the repaired primitive. This is not a substitute for the required
  qualified external review.
- The subsequent root checkpoint above now composes the primitive through
  launch → bounded await/COMMIT → continuous signal/crash monitoring. No
  actual gateway + synthetic + PostgreSQL composition run, cross-UID
  credential-denial proof, container startup, browser acceptance, full suite,
  or frozen startup suite has been claimed. Ordinary startup remains forbidden
  from migrating, seeding, restoring, or starting research.

### Synthetic staging database contract — TASK 6/7 LOCAL TRANSITION AND RESTRICTED-RUNTIME PROOF PASS / LIFECYCLE GATES PENDING

- Work resumed from the owner-pinned clean checkpoint
  `bfcd2bc8f0da5c33b1f63bae59737ad19057a3dc`, tree
  `51c631338d78197f04189db233be66bab7c56503`, on the sole-writer branch
  `codex/railway-staging-delivery`. The first recoverable implementation
  checkpoint is `c78ab530982ba7fe5797fe9d884efe3df51d78da`, tree
  `78d5a957d53383afff362121e0cb6584739f22b9`. It is local-only at this
  handoff update and is not a release candidate.
- The staging-only V2 transition leaves migrations 001–016 and legacy
  behavior unchanged. It separates administrative bootstrap, constrained
  provisioning, no-login ownership, and a non-owner runtime login; replaces
  broad ownership reassignment with enumerated objects; installs exact
  staging successors for the integrity consumers derived from 014, 015, and
  016; and refuses partial/conflicting state rather than repairing it.
- The exact matrix is 60 readable application relations, 28 writable
  relations / 36 operations, 14 `USAGE`-only sequences, 46 routine
  signatures, and 156 canonical records. Matrix SHA-256 is
  `14c6d54c55b51b6b1dd42ff67645318411d3cbabc3cbe415c070e7cefc51f289`.
  The immutable development-v2 fixture manifest is
  `08fd401f70ad55f7957b09bd47e99797a648d1f7ba2c0c86e24f5d0034683ec1`.
  Exact post-bootstrap predecessor and successor catalogs are
  `59ebe68a203511cb54d2d02d7c73ef44cb1ee3887f2c85effbaa08f7276cceda`
  and
  `0690b5c784b48b1bb82fc7022bc7695d8eb5195f8da0edd90a5437a2bb1089fc`.
- Two independently initialized PostgreSQL 16 databases with distinct
  administrator identities reproduced the same fixture, predecessor,
  successor, and 014/015/016 staging identities. Python and SQL global
  projections were equal. A late injected transition failure rolled back to
  the byte-for-byte predecessor identity; exact reapplication returned a
  verified no-op. Missing, wrong, and malformed markers failed through the
  installed SQL assertion, including the prior NULL-handling case. An
  unrelated role/database/schema/table sentinel remained unchanged.
- A real `buffalo_synthetic_runtime` connection completed the early canonical
  causal chain on a fresh fixture: stale-V1 retirement, exact SUP-001 mapping
  and selected offer, V2 demand, ACCEPT review, one internal DRAFT, packet
  build, and idempotent replay. Exact controls were
  `(1,1,1,1,1,1,2,1,1,1,2,1,1,1,2,1,0)`; the verified fixture CURRENT break
  was six cases at `$9.50` = `$57`; the packet had 13 members; terminal state
  was `RUNNING / PACKET_BUILT / INTERNAL_DRAFT_ONLY`; non-DRAFT POs, release,
  and Shopify calls were zero. Runtime attestation remained
  `517843a848fd07e5fc62b9713279a8bcfc52a782890aee68c7d900dd3600d77a`
  and the immutable fixture hash did not change.
- The original database checkpoint passed `11/11`; it is superseded by the
  **15/15** real-PG database module and exact **1,388**-test registered
  discovery recorded above. Compilation, `git diff --check`, and the bounded
  credential scan passed. This is not a full-suite result.
- Remaining gates are private initial-transfer dump/restore;
  actual-process integration of the now-tested generation-bound synthetic
  readiness and root-composition primitives; portable container startup;
  authenticated browser,
  restart, research-closure, and resource acceptance; authoritative full suite
  and 10 startup tests; attributable independent review; clean freeze and
  non-force WIP publication. External Claude review is unavailable because
  the installed client is unauthenticated, and Cursor is absent; until that
  changes final status must remain `REVIEW BLOCKED`. The accepted staging
  design continues to exclude bulk price upload from public routes.

### Railway staging source recovery — EXACT SOURCE PRESERVED / WIP TRANSFER ONLY / NOT ACCEPTED OR DEPLOYABLE

- The original source worktree was recovered at
  `/home/runner/workspace/.ai-auth/codex/worktrees/railway-staging-delivery.20260929/repo`.
  It shares the Git common directory of the private-V3 source repository and
  was on `codex/railway-staging-delivery` at clean committed parent
  `6269bf29b8d70079a9a224025443ffac38f17192`, tree
  `c0826857494ef54d48fd4adb1fa1336185f02b6e`, plus 16 modified tracked files
  and five untracked source/test files. No reset, cleanup, pruning, stash,
  reconstruction, or private-payload scan was performed.
- The exact recovered dirty source was preserved without semantic edits as
  implementation commit `d7918edd19f97d67f0e066aa84d06cbda9ccfc8c`,
  tree `f726a3839a7e307a8123aea18cc71b204c4a16b8`. It contains the gateway,
  synthetic/research worker transport, lifecycle, readiness, validation,
  runtime, supervisor, approved staging design/plan, and registered tests.
  Its runner declares an exact 1,295-test population.
- The interrupted 1,295-test execution remains incomplete and non-green. No
  retained textual execution log or source-to-evidence manifest was found, so
  its exact pre-preservation dirty-tree identity and the reported 59/59,
  197/197, and research-readiness review target/scope remain **UNVERIFIED**.
  They must not be attributed to `6269bf29...` or `d7918edd...` as proven
  execution/review evidence.
- The hook failure is resolved diagnostically, not by changing source: the
  worktree held the exact inert hook bytes but materialized
  `scripts/post-merge.sh` as mode `0700`; Git records the same blob as
  executable mode `100755`. A fresh transfer must verify mode `0755` and run
  the unchanged exactness test. The hook contents/test expectation were not
  loosened and no post-merge action was activated.
- The public destination is the dedicated WIP branch
  `codex/railway-staging-delivery`. Before transfer it did not exist remotely.
  The sole workflow has read-only contents permission and triggers only for
  pushes to `main` or pull requests targeting `main`; a WIP branch push has no
  deployment-capable trigger. The newly publishable lineage and recovered
  delta contain source/text only; bounded scans found no credentialed URL,
  private key, live verifier, private payload/archive/dump/evidence bundle, or
  unrelated file. Synthetic Argon2 assertions remain test data only.
- The first non-force publication and an independent fresh clone verified WIP
  tip `56d51b24361065ce300a09ae39bed38073253c03`, tree
  `089f3da45d23cb1f26ee49cf3347590ae0fca125`, before this final
  documentation-only verification child. `git fsck --full` passed; the source
  and fresh-clone 439-path raw tree manifests both hashed to
  `760df3175502f51c04b9270c1fcb401f0cd329230e53c13c3db9faac9b21e952`.
  The fresh checkout materialized the unchanged 76-byte inert hook as mode
  `0755`, and every sampled gateway, worker, runtime, validation, design and
  test path was present. The recovered branch is 19 commits after exact PR #24
  head `e25704e117a3c5bede843cac65ddfdeb7f30024f`. The paused receiving checkout
  `5d5c9a22a56f599f023e0e440eead6a99ef39440` has 314 tracked paths and zero
  `staging_*` paths; the recovered source has 439 tracked paths and 23
  `staging_*` paths. Their merge base is `5f86eee6...`; the receiving checkout
  is not the staging source and was not modified.
- This recovery grants no acceptance, merge, deployment, database, private
  transfer, Shopify, supplier, purchasing, or PO authority. The next writer
  must implement and test the separately approved synthetic-staging database
  contract, rerun focused/startup/authoritative validation, and obtain the
  required independent review. It must preserve the incomplete 1,295-run
  classification and re-run the affected hook safety test in its own clean
  checkout.

### Railway staging delivery — TASK 4 LOCAL IMPLEMENTATION, STATIC GATES, AND BOUNDED SEMANTIC REPLAY PASS / EXTERNAL REVIEW AND STARTUP INTEGRATION REMAIN

- Task 4 resumed from the owner-pinned clean commit
  `536f54d830c82395566237d7da15875248a15465`, tree
  `68ee46255d6abca1d4877bff55b23df2a6de6a4d`. The retained accepted dependency
  inventory is unchanged at 21,834 bytes and SHA-256
  `a5d0862c7b37fa729e95dfd3c510c7dd69dda05b96512d3974ba6a567cbc1eb1`;
  the accepted transfer manifest remains SHA-256
  `1e2477f9221877c496130ee1458e608e0aaa3d3ffbf41729a46520d289b239c8`.
  The original 75-member available-record commitment remains historical
  evidence: 71 host records / 1,030,613,679 bytes plus four accepted-Git
  records / 385,518 bytes = **75 / 1,030,999,197**. Its derived membership
  SHA-256 is
  `d8514a0b795bd5e588df4a8995b4a8003f5182f9aba4ab4aff10da11e5a99395`.
  The earlier 1,265-byte aggregate correction remains separate; no causal
  explanation is asserted.
- The owner-authorized additive deployment inventory is exactly **77 records /
  1,031,003,702 bytes**: **73 host / 1,030,618,184** plus the unchanged **four
  Git / 385,518**. Its body identity is
  `285381c6bab3c11427e83c37765b9e728bc987af16e6f6b3b5e914d9fe68f1b1`;
  its canonical file is 49,648 bytes with SHA-256
  `97fd10669302a2158882d08102b8d306b51b6b3c61bae6941ac957ef787238b2`.
  It references the unchanged accepted V1 identity and adds only the two
  reader-pinned A1 auxiliaries. No accepted A1 source manifest, archive,
  payload, Git lineage, reader contract, or original inventory was edited or
  relabeled.
- The exact +4,505-byte auxiliary delta is:
  `a1-package-v1/Buffalo_Daytime_Final_Deliverable_Hashes.json`, 1,320 bytes,
  SHA-256
  `cd5b6a5d7f0db4d9e0e0d21595c93701aeb70f0d2cd18a1c54f2f05bfc2e388e`;
  and `a1-package-v1/Buffalo_Daytime_V5_Portable_Handoff.md`, 3,185 bytes,
  SHA-256
  `aba5558cda8d5f2f8b919bc07720d99c319845e126d76e3d6837b59f785119bd`.
  Accepted reader code pins both identities and requires them in the exact A1
  top-level set. Actual regular mode-0600 bytes matched those pre-existing
  expectations. A bounded metadata/text scan found no credential, session,
  private-key, token, credentialed URL, database URL, or unrelated-private-work
  signal. This dependency addition is not linked to the earlier +1,265-byte
  correction.
- New code implements deterministic manifest-backed membership, complete safe
  diagnostics, stable descriptor reads, exact source/deployment modes and
  ownership roles, two-pass source stability, and one whole-release atomic
  no-replace publisher for `payload/`, `deployment-inventory.json`, and
  `source.git`. Restart validation rechecks canonical manifest bytes, exact
  payload membership and hashes, link counts, every Git commitment, a minimal
  sealed bare-store filesystem layout, and the two code-owned 0644 policy files
  beneath exact root-owned 0755 image directories. Neither private payload
  bodies nor the source bundle is added to Git or an image.
- Immediately before the irreversible no-replace rename, the publisher rehashes
  all 73 host sources, descriptor-copies and rehashes the original bundle, and
  revalidates the code-owned image policies. Post-copy host, bundle or image
  drift refuses publication. Git subprocess output is bounded while the child
  runs, and sealed-store files plus total bytes have pre-Git bounds.
- The accepted source bundle independently rebuilt and publicly revalidated as
  one complete SHA-1 history: tip
  `608929ad00adfd2eefaab29449743c5a3f0f035e`, tree
  `68a72c84d26dc15e0e0c8075dd2c1c6bc46d00b8`, sole parent
  `223c0ae6ba89248223cc9093579e195295b7024e`, 2,831 exact reachable/all
  objects, 303 commits and 396 tip-tree entries. Object-set SHA-256 is
  `63a229b5c3a6fc6ecdf24cd2c0d79b982482823573251e44200531082948893b`;
  raw tip-tree SHA-256 is
  `5efe948332c007a3c74332ab5382679f64c6f95a6e31bdcd3a040dfd02253f14`.
  Shallow, graft, replacement, promisor, alternate, hidden-object, extra-ref,
  hook, remote, unexpected-config and unrelated-store state fail closed.
- The real revised manifest rebuilt and round-tripped exactly; the real
  73-member host closure rehashed to 1,030,618,184 bytes with membership
  SHA-256
  `d9cc055cbccfadd105c4fc104afac8e8bc98de7c8a6d44e2a1a0de5c33e60784`
  and `source_unchanged=true`. Focused Task-4 tests passed **36/36**. Adjacent
  unchanged-reader/workspace/V3/corrected/viewer tests passed **75/75**.
  Compilation and `git diff --check` passed. A supplementary same-model
  read-only review reported no remaining Task-4 P0–P2 finding; it is not an
  attributable external review.
- The owner-authorized bounded diagnosis/recovery work began from the resolved,
  clean full commit `59a20ca6288d48a43bf12488a618a69d58d3bbb1`, tree
  `b7850c34d01c84f69f4d69d25a42fb264d235919`. The prior attempt remains
  separately and correctly classified as **failed closed before semantic
  computation**. It used clean commit
  `63f16d058f1b09b047c98243ed998c065ba969e7`, tree
  `37fd0ecda28e17372d1a92546974ef43c1d37e85`, supervisor SHA-256
  `c977c54f86491002be2efa020bec134edcac0f0a0c0d8d95b1746b3fdcb3995c`,
  and the unchanged audit SHA-256
  `0ff0d882aff021f7dc5070ac4d8b96b8a87be7a44df0a4a0fd48af173f2aa2ca`.
  Child exit was `1` after 2.759 seconds, with no semantic result, zero stdout
  bytes, and 470 stderr bytes retained only as SHA-256
  `61f995aff583a44afaebd8b7e58ced1e09114042e90ae6dd319ba2bee15eb959`.
  Raw diagnostic text was not retained or emitted.
  Its source closure was unchanged at
  `025f44429b5363ec96c833018a0e42643d1e3d7ecfbf1005f12afb5071bf9340`,
  cgroup peak was 40,288,256 bytes, all resource-event deltas were zero, and
  cgroup cleanup completed. Its private mode-0600 report remains unchanged at
  `task4-semantic-replay-63f16d0-Y5G8jN`, SHA-256
  `f21dd8790117451a7ee2bf2854ae767e91d9cc527bd12fd8dfffa8cd7901568b`.
- Static diagnosis was conclusive, so the authorized 120-second diagnostic
  reproduction was not consumed. The retained stderr byte count and digest
  exactly match the sanitized Python 3.13 traceback for `RuntimeError` at the
  private audit's accepted-parent preflight; the semantic reader call was not
  reached. The failed launcher used `unshare --map-root-user`, so unchanged
  host UID/GID-1000 files appeared as UID/GID 0 inside the child namespace.
  `accepted_parent_snapshot()` deliberately binds the numeric UID of all seven
  directories and eight files: the code-owned UID-1000 reconstruction is the
  accepted SHA-256
  `61cc5ce121a244ed7d61b4a4a8a5b964cbb8581a2dc1c0431f8a4519ebe411c9`,
  whereas the namespace-remapped UID-0 reconstruction differs. Exact outer
  closure equality, unchanged reader code, and matching interpreter and Git
  lineage rule out payload, reader, Git, or resource drift for that failure.
- The minimum correction changes only private launcher setup: use
  `--map-current-user --keep-caps`, assert UID and GID 1000 in separate
  fail-closed shell commands, mount the 64-MiB scratch tmpfs with explicit
  UID/GID 1000, then drop every effective, permitted, inheritable, ambient and
  bounding capability under `no_new_privs`. The final recovery supervisor is
  45,988 bytes, mode 0600, SHA-256
  `b29c7f7d7e4789f09228b375b24fc5ea9e47898fa793062f1e22be867cf2a14f`;
  the aggregate-only audit and deployment inventory remained byte-identical at
  SHA-256 `0ff0d882aff021f7dc5070ac4d8b96b8a87be7a44df0a4a0fd48af173f2aa2ca`
  and `97fd10669302a2158882d08102b8d306b51b6b3c61bae6941ac957ef787238b2`.
  No accepted bytes, membership, hash, reader contract, semantic calculation,
  trust boundary, dependency location, or resource limit changed.
- A bounded sentinel preflight stopped at the exact expensive semantic boundary
  without invoking it (`semantic_replay_started=false`, boundary calls `1`).
  An earlier focused preflight self-refused at its `runtime_isolation` test
  because that test treated the inherited sysfs network listing as a
  namespace-scoped interface list; semantic replay did not start. The corrected
  check uses the child namespace's socket interface set (`lo`/`sit0`) and did
  not weaken network isolation.
  It passed in 4.467 seconds with UID/GID 1000, all capabilities empty,
  `no_new_privs`, read-only cgroup view, hidden host `/proc`, isolated network,
  exact parent/manifest/module/Git-lineage checks, unchanged source closure,
  43,688-KiB process HWM and 32,526,336-byte cgroup peak. The final preflight
  script SHA-256 is
  `48ff9ac9f65e57592e3f2fcfadb65ec6f203e3dd11d0f88f6abb0566ac0dd995`;
  its canonical PASS result SHA-256 is
  `3685ad06290eff301d222572a9ab03ddae76097fdaf3346e7a2791df3ec53a3e`.
  The Codex same-model read-only roles `task4_recovery_diff_review`,
  `task4_recovery_isolation_review`, and `task4_recovery_gate_review` reviewed
  the exact diff, isolation contract, and launch/evidence gates. The diff review
  found one fail-closed shell-assertion issue in an intermediate harness; the
  writer fixed it before execution, and all three roles re-reviewed the final
  hash with no P0-P2 finding. These reviews are not represented as attributable
  external security review.
- Exactly one newly authorized complete recovery replay then ran in the new
  private evidence root
  `task4-semantic-replay-recovery-59a20ca-rYWancBL` and **passed actual semantic
  validation**, not merely process exit. It exited `0` after 1,318.02 seconds;
  the canonical aggregate result is 1,931 bytes, mode 0600, SHA-256
  `36e7df4512ae2c97faf794f90ab46bdc58a569a801e17eb425256872ed3ab69e`.
  Workspace, manifest and projection identities are exactly
  `031dfc5f8e4ed83f14184fc0d324dfc99c6af02bf3896bd493ceeaebed62451a`,
  `1387c28db7e458e196fa1961e55db3289bbb2855eb35b39a10deb814fc673353`
  and `650236984b3a95c7ade245b210000153bd93353ddea3cbcf9473e18851efeb3a`.
  All four artifact sizes and hashes match the accepted manifest. Exact controls
  are 2,009 variants, 1,365 CALCULATED, 644 NOT_APPLICABLE, 0 BLOCKED and 0
  NOT_PROCESSED for H3/H10/H17; 1,365 sidecars; raw point/target/unique counts
  38/136/151; and corrected point/target/unique counts 0/0/0. H3/H10/H17
  numerical-zero counts are 871/824/821. Membership controls are current 2,009,
  eligible 1,365, parent NOT_APPLICABLE 601, reviewed-prior BLOCKED 43,
  corrected NOT_APPLICABLE 644, and corrected BLOCKED 0. The accepted parent
  remained identical before and after.
- Recovery containment passed: maximum process HWM and `wait4` RSS were
  3,762,608 KiB (below 5 GiB); cgroup peak was 3,869,597,696 bytes (below 6
  GiB and the unchanged 5-GiB-minus-page hard limit); child stdout and stderr
  were both zero bytes; all memory high/max/OOM/OOM-kill/group-kill and PID-limit
  deltas were zero. The exact 75-file physical source closure was unchanged
  before/after at SHA-256
  `025f44429b5363ec96c833018a0e42643d1e3d7ecfbf1005f12afb5071bf9340`;
  the dedicated cgroup emptied and was removed; controller state was restored;
  and the repository remained clean at the pinned commit/tree. The canonical
  2,071-byte mode-0600 recovery report SHA-256 is
  `ac4dde4d465ba169554358c1d0c501b5eaa773872ef6a49fb82b3a4bfe36a1f7`.
- The authoritative suite registration/full run remains Task 10 as the approved
  plan specifies. Crash-left staging reconciliation remains an explicit
  single-supervisor Task-5/Task-11 lifecycle gate. The Task-4 local
  implementation, static, source-bundle, revised-inventory and bounded semantic
  gates now pass, but public exposure/private-data transfer still require the
  broader attributable independent security review and later startup/restart
  integration gates. No private transfer, Railway setting, deployment,
  database, domain, GitHub state, Replit state, Shopify state, scheduled job,
  or purchasing state changed.

### Railway staging delivery — TASK 3 LOCAL MILESTONE PASS / NONDEPLOYABLE / NO EXTERNAL STATE CHANGED

- Work is isolated on `codex/railway-staging-delivery`. The unchanged accepted
  source/CI starting point is `e25704e117a3c5bede843cac65ddfdeb7f30024f`
  (tree `5a76089cc0eadb7f51d54da255cb611a12e2e636`). The approved design and
  plan are commits `b9cf8aa9e80f0bfee5e00da9588d09427d25c3df` and
  `7d081653d6456e4f73d62c4475eea02276e8e24a`. The completed local Task-3
  checkpoint is `3f298b57c7210b54d5dab57dead0d10b566a7920`, tree
  `459a095ed11765560775047973ff36557072c4ab`.
- Tasks 1–3 now provide the bounded owner-passphrase/session/CSRF gateway,
  explicit route policy, mutually exclusive legacy-local versus staging worker
  boundaries, fixed staging identity/capability construction, canonical HMAC
  assertions, Linux `SO_PEERCRED` enforcement, exact AF_UNIX listener/path/DAC
  validation, bounded worker transport, fixed child environment/argv/FD
  contracts, authenticated parameter-free research control primitives, and
  retryable process-group/key cleanup. Existing loopback and private-research
  authentication meanings remain the default when staging mode is absent.
- Focused locked-environment validation passed **169/169** across staging
  access, assertions, config, gateway, composition, worker transport,
  supervisor, legacy local access, private research app, and Replit startup.
  The gateway suite additionally passed ten consecutive runs (**350/350**) to
  close the reproduced floating-point login-challenge regression. Compilation
  and `git diff --check` passed. Two supplementary same-model read-only reviews
  reported no remaining Task-3 P0–P2 finding; they are not represented as an
  attributable external review.
- This checkpoint is deliberately nondeployable. Task 5 still must implement
  the concrete cross-process PREPARE/COMMIT/DISABLE channel, gateway pending/
  active state, research readiness, restart rotation, and on-demand lifecycle.
  Task 8 still must install the package and implement the real root bootstrap,
  container users/groups/directories/listeners/inherited FDs/signals/cleanup.
  The current Task-4 entry above supersedes this historical Task-3 next-step
  statement. Tasks 5-13 and all still-applicable acceptance gates remain
  outstanding; Task 4 has only the explicitly recorded external-review and
  startup/restart integration gates left.
- No Railway setting, deployment, domain, volume, variable, database, bucket,
  GitHub branch/PR, Replit deployment, Shopify state, scheduled job, public
  endpoint, or purchasing state was changed by this implementation milestone,
  and no private research payload was transferred. `procurement/docs/PHASE_STATUS.md`
  is unchanged. The next previously authorized local implementation slice after
  the current Task-4 checkpoint is Task 5; no deployment or phase advancement
  is implied.

### Corrected-V3 memory-lifetime remediation — MACHINE VALIDATION PASS / OWNER ACCEPTANCE PENDING / OPERATIONAL AUTHORITY BLOCKED

- The confirmed starting checkpoint is commit
  `85f454aaef1be5c7d6d2cb1262d540b1901c8b04`, tree
  `f70d42dd196e6b8fca56ff39b54f737593b4d7b0`. The approved design is its
  direct child `b188eaddc23359f8ccae1fec7aac2b1f2827c185`, tree
  `f7b45776e4ad3b155eabebeb00db7ce631001055`. The exact implementation is
  commit `223c0ae6ba89248223cc9093579e195295b7024e`, tree
  `3daaa79a1d622fa99a8625df9e044303b35f9119`, on branch
  `codex/private-v3-memory-remediation`. The implementation worktree was clean
  before this handoff-only update.
- The failed Build 1 workspace
  `3142adf1bb651bcf032c8f7bc8265428ff149c313be06434393b5c12b4df97b9`
  remains **MATERIALIZED BUT UNCONFIRMED**. Build 1 exited 137 after one
  invocation, with a cgroup OOM kill during post-publication semantic replay;
  no semantic replay success was recorded. It was not promoted, reused as the
  final workspace, or accepted into the implementation lineage. The accepted
  parent snapshot remained byte-identical.
- The demonstrated defect was heavyweight lifetime overlap, not forecast
  math: legacy verified-source registries strongly retained source objects and
  canonical bytes; the publication frame retained parent/source/projection and
  all rendered artifact payloads; and full semantic readback then loaded a
  second artifact set, rebuilt parent/corrected graphs, and rendered expected
  artifacts while those objects remained reachable. GC could not establish a
  reliable boundary while registry and frame references were still strong.
- The implementation makes legacy capability retention weak-lifetime and adds
  proof/identity-checked explicit release/tombstones; transfers freshly built
  corrected projections through an owned-seal path; uses authenticated borrowed
  views only for internal read-only work; preserves detached public validation
  and filter results; ends the publication frame before replay; explicitly
  releases source, parent, projection, artifact and registry references; and
  performs compact semantic readback with sequential per-artifact comparison.
  Exception paths sever owned graphs. `gc.collect()` is advisory only and is
  not part of the correctness protocol. The public reader contract remains
  backward compatible.
- The 14 implementation files are:
  `procurement/src/procurement_os/private_research.py`,
  `private_research_projection.py`, `private_research_v2.py`,
  `private_research_v3.py`, `private_research_v3_corrected.py`;
  `procurement/tools/build_private_v3_corrected_research.py` and
  `procurement/tools/run_tests.py`; and tests
  `test_persistent_mapping_foundation_contract.py`,
  `test_private_research_tools.py`, `test_private_research_v2.py`,
  `test_private_research_v3.py`, `test_private_research_v3_corrected.py`,
  `test_private_research_workspace.py`, and
  `test_supplier_format_conformance.py`. The implementation delta is 1,850
  insertions and 282 deletions. It adds lifetime/release/replay/error-path
  coverage and updates only the independently derived test floors; there is no
  schema, migration, forecast-math, model-selection, FVA-policy, pricing,
  inventory, purchasing, PO, Shopify-write, or deployment change.
- Final focused lifecycle/capability/replay/workspace/tooling validation passed
  **45/45**. Direct tests cover weak collection, explicit release while values
  remain live, identity/proof/tombstone refusal, hostile foreign mappings,
  publication-before-replay boundaries with GC disabled, parent/source graph
  death, one-at-a-time artifact-byte lifetimes, exception cleanup, tamper/hash/
  semantic/lineage/accepted-parent mismatch refusal, deterministic retries, and
  detached public results. The focused corrected browser environment module
  separately passed **17/17** with pinned Node and Chromium. Static semantic
  comparison found exact byte equality with the pre-remediation implementation
  across V1/V2/V3/corrected projection, coverage, HTML, CSV, filtered rows,
  schemas and row order.
- One instrumented real corrected build on exact `223c0ae6...` exited 0 after
  2,526.889s. Measured `wait4` process peak RSS was **3,773,936 KiB**
  (hard gate below 5 GiB); the same-FD isolated cgroup peak was
  **3,865,370,624 bytes** (below 6 GiB); child and root OOM, OOM-kill and
  OOM-group-kill deltas were all **0**; exit 137 was false. Evidence is
  `real-build-memory-isolated-223c0ae-20260926T202543Z`.
- The required independent second complete build/readback also exited 0 after
  2,370.506s, with peak RSS **3,773,932 KiB**, cgroup peak
  **4,367,605,760 bytes**, and zero OOM events. Its stdout, all identities and
  artifact records were byte-identical to the first build. All seven immutable
  records retained exact bytes, SHA-256, mode, owner, mtime and non-symlink
  state. Evidence is
  `deterministic-build-isolated-223c0ae-20260926T211319Z`.
- The fresh accepted corrected workspace is
  `031dfc5f8e4ed83f14184fc0d324dfc99c6af02bf3896bd493ceeaebed62451a`;
  corrected input is
  `a03b54022e1363e53bdfe5b42ce7a811af4470436f9723286716e570cee1a82c`;
  creation delta is
  `9d58607e0845d4a2f71c5da9ca6dce2b3760707d8356229ad19488d5ea0ddbe9`;
  parent V3 input is
  `f4f881df40ef5b7275a3ae2b15f3e7004e08e629916a40f71c651687abebe410`;
  and corrected logical projection SHA-256 is
  `650236984b3a95c7ade245b210000153bd93353ddea3cbcf9473e18851efeb3a`.
  Corrected artifacts are: `coverage.json` 10,684,242 bytes / SHA-256
  `0207ca46da3a8a86bc66708250f8365c169abba6c0af90fe7cbb5cb8bb71db32`;
  `owner-preview.html` 21,144,726 /
  `d306c10d1e1e7298edbfb55c03a516520be3e6f1c6e914fa67b9cb88939ec95a`;
  `owner-worksheet.csv` 17,347,994 /
  `ab0e427a8252008ac55e086aa2ff8eba00bf8d06a500773ec642d09bdbdf6f30`;
  and `projection.json` 191,788,544 /
  `eb54bc5f68094b1b87c78e6fbe76500d3f317616f7695c4b2d70a7d0318da18d`.
- Bounded aggregate semantic replay passed with `failures=[]` and accepted
  parent before/after equality at snapshot SHA-256
  `61cc5ce121a244ed7d61b4a4a8a5b964cbb8581a2dc1c0431f8a4519ebe411c9`.
  Evidence is `corrected-v3-aggregate-audit-isolated-223c0ae-20260926T223447Z`;
  report SHA-256 is
  `7b9307298ef5f9af4fec6727518c0e01f0314924ee5571ddae0cd0fc01930c9f`.
  The audit ran once, exited 0, peaked at 3,777,180 KiB process RSS and
  3,954,843,648 cgroup bytes, and recorded zero OOM deltas.
- Exact population and membership controls pass for H3/H10/H17:
  **2,009 current**, **1,365 CALCULATED**, **644 NOT_APPLICABLE**,
  **0 BLOCKED**, **0 NOT_PROCESSED**. The six membership controls are current
  2,009, eligible 1,365, parent-not-applicable 601, reviewed-prior-blocked 43,
  corrected-not-applicable 644 and corrected-blocked 0. The exact 43-row delta
  converts the prior blocked membership to corrected NOT_APPLICABLE. Corrected
  point, target and unique cumulative coherence violations are all **0**;
  independently reported raw-parent counts remain 38, 136 and 151.
- Historical controls remain unchanged: 138 complete days from 2026-05-04
  through 2026-09-18; source partitions are 5,722 extension rows plus 9,431
  replacement rows = 15,153. Raw and ledger signed totals both equal 21,984
  net units, $343,005.83 net revenue, $250,749.53 historical COGS and 15,153
  rows. Allocation is 12,148 direct rows, 2,869 historically allocated rows,
  132 quarantined rows and four absent-current target rows. Eligibility remains
  73 parent-first-day plus 1,292 pre-window exact IDs = 1,365; missing evidence
  is 600 post-start creations, one first-history-day record and the reviewed 43.
  Identity authority remains 2,029 approved self-identities, 3,301 seed alias
  rows, 1,055 conflict-free aliases, 343 original Phase-4 rows, 280 terminal
  rows and 56 terminal safe alias families. All 1,365 sidecars reconcile; joint
  score recomputation mismatches are 0.
- The corrected authoritative repository suite ran exactly once in its fixed
  sanitized environment and passed **1,003 discovered / 1,003 executed /
  1,003 passed**, with failures, errors, skips, expected failures and unexpected
  successes all 0. Unittest time was 1,038.216s, runner time 1,054.421s and
  supervisor time 1,057.027s. Raw log SHA-256 is
  `b0f780b71a24fdc98cd42042a76204076fbce4795d89a230b4b1778d58ef33b7`;
  cgroup peak was 1,897,639,936 bytes and OOM deltas were 0. Evidence is
  `authoritative-suite-corrected-env-223c0ae-20260927T000750Z`. The earlier
  997-pass/2-error/4-skip run remains preserved as a harness-environment FAIL:
  its sanitized PATH omitted host Node/Chromium; it is not relabeled or used as
  acceptance evidence.
- Startup validation invoked the exact 10-test module once; the child exited 0
  and reported `Ran 10 tests in 0.004s` plus terminal `OK`, so the startup suite
  is **10/10 PASS**. Its outside-Git parser honestly remains `gate_pass=false`:
  one passing fail-closed test intentionally wrote an expected application
  `ERROR` line to the same stderr stream before unittest emitted a standalone
  `ok`, while the parser counted only same-line `test ... ok` records. The raw
  bytes and false wrapper field were preserved and independently adjudicated;
  no rerun occurred. Evidence is
  `startup-validation-223c0ae-20260927T003552Z`.
- Static/security validation is PASS. The corrected offline `uv 0.12.3` lock
  check exited 0 with pinned Python; 156 Python files compiled; shell syntax and
  diff checks passed; the exact 14-file implementation inventory/modes passed;
  no secret, private-data, generated-artifact, protected business/schema, or
  high-risk-literal drift was found. Evidence is
  `static-security-gates-223c0ae-20260927T005015Z-D9czq3` plus final
  `static-security-adjudication-223c0ae-20260927T005926Z-2QEIll`. The original
  offline uv attempt that omitted `UV_PYTHON` remains preserved as an
  environment failure rather than being rewritten.
- Fresh canonical Chromium acceptance on exact `223c0ae6...` completed initial
  **72/72** and restart **72/72**, with 38 requests and 38 responses per phase,
  all authentication/no-store/read-only/all-target checks true, four guarded
  targets per phase, no unsupported/unattached/unguarded/live-detached target,
  and no external HTTP, WebSocket or unexpected-scheme request. Both phases
  downloaded the four exact canonical artifacts. The tracked harness invoked
  once, exited 0 with no signal or stderr, and proved two server sessions, two
  Chromium sessions and all four owned process trees stopped; it removed the
  runtime/auth material and revalidated source before finalizing its result.
  Primary evidence is
  `corrected-v3-browser-acceptance-post-rollover2-223c0ae-20260927T144400Z-WaUU6N`;
  acceptance-result SHA-256 is
  `9f9ef00a659aa7ec6c2d60109629b233288e1a845afa763434b2aa06b093d15a`.
  Browser `wait4` max RSS was 3,799,740 KiB, isolated cgroup peak
  4,625,575,936 bytes and all OOM deltas were 0.
- The auxiliary browser supervisor's original `gate_pass=false`,
  `ports_gate_pass=false` and `natural_cleanup_gate_pass=false` fields remain
  unchanged. Its immediate post-exit probe used a plain bind without
  `SO_REUSEADDR`, unlike the canonical tracked harness, and therefore conflated
  normal TCP teardown/TIME_WAIT with a live listener. Samples show both ports
  last listening at 16:30:25Z and no listener from 16:30:26Z through child exit;
  the cgroup and residual-process sets were empty. A delayed read-only check
  found no `/proc/net/tcp` entries, connection refusal, and successful plain and
  reusable binds for both ports, with runtime/temp absent. Three independent
  same-model read-only reviews found no P0/P1/P2 and concluded no rerun was
  required. The separate immutable `PASS_NO_RERUN` adjudication is
  `browser-acceptance-adjudication-223c0ae-20260927T164415Z/adjudication.json`,
  SHA-256
  `9e927bac7801bfbd4a519bc30d6a3de1e8baf2403030064873146af4fefa4948`.
  Earlier infrastructure-interrupted or pre-exec browser roots remain separate,
  are not combined with this PASS, and had scoped auth/temp remnants removed
  after metadata-only interruption adjudication.
- Final cleanup found no owned build, suite, PostgreSQL, viewer, Chromium,
  Node/CDP, listener, isolated-cgroup PID, runtime secret, temp root, test DB or
  task process. The seven corrected immutable records remain exact, accepted
  parent snapshot remains unchanged, and no production database, Shopify,
  browser external-network, purchasing, supplier, PO, deployment, push, PR or
  merge action occurred.
- Same-model Codex review is supplementary: exact-diff semantic review and
  focused/static/browser evidence reviews found no remaining P0/P1/P2. No
  Claude Code, Cursor or other external-model review occurred, and none is
  claimed. ChatGPT/owner business-rule and control-total acceptance remains the
  next review boundary. `procurement/docs/PHASE_STATUS.md` is intentionally
  unchanged because no official program/phase milestone changed.
- There is no remaining machine-validation blocker inside this narrow memory
  remediation. Exact next authorization boundary: stop after this handoff and
  obtain owner acceptance. Any ABC work; supplier mapping, price or pack
  approval; trusted incoming/open-PO work; vendor calendars; net need or
  economics; purchasing recommendation; DRAFT, PO or order action; Railway
  migration; deployment; production activation; production DB or Shopify write
  requires separate explicit authorization.

### Private V3 final acceptance — VALIDATION GATES PASS / DELIVERY PENDING / OPERATIONAL AUTHORITY BLOCKED

- Authorization clock: T0 `2026-09-23T21:46:10Z`, packaging reserve
  `2026-09-23T23:16:10Z`, hard stop `2026-09-23T23:46:10Z`. Work remained
  on `codex/private-v2-research-input` in the isolated checkout. The protected
  checkout and remote refs were not changed.
- The frozen runtime/browser baseline remains
  `a438a69cb05dd4f7dfb990e14de33f208dab7ccf` / tree
  `2dacc029f088a7d44feb537d9784dc9f6a6924dd`. Its direct test-only child is
  `62383f48aae9bbd401754bba543659c2b6543023` / tree
  `686f8e5744f4f40bd916fb8f29c502a36508ca0b`. Only
  `procurement/tests/test_persistent_mapping_foundation_contract.py` and
  `procurement/tests/test_supplier_format_conformance.py` changed: their
  independently specified exact population expectations now match the
  independently reconciled 947-test registry, while exact-total,
  reduced-registration and pre-run deletion-detection checks remain fail
  closed. `procurement/tools/run_tests.py` and all runtime code are unchanged.
- Focused validation passed **12/12** in 1.541s; raw log SHA-256 is
  `0fe02f3a141ce0f03d1aae68032df1d05cf24346793f43363485c8a7664ee20f`.
  The exact two-file patch SHA-256 is
  `e6aa152005566e71ad861cf6cd0df73511a1f76731ce8ec63c6140d6dfcac141`.
  One bounded read-only reviewer independently reconciled 947 discovered
  tests and 947 registered floors, exercised both negative cases, confirmed
  the reduced suite refuses at 946 before runner execution, and found no
  P0/P1/P2 issue.
- On exact `62383f48...`, the authoritative wrapper passed **947 discovered /
  947 executed / 947 passed**, with failures 0, errors 0, skips 0, expected
  failures 0 and unexpected successes 0. Runner time was 1304.922s and wrapper
  time 1323s; raw log SHA-256 is
  `ef93115b5a08e1b9674320a89eb893d86b68dd66ce4592bd92a878a74fa3121e`.
  After verified PostgreSQL cleanup, startup validation ran exactly once and
  passed **10/10** in 0.005s; raw log SHA-256 is
  `613651f9a638a300d82c649547b5cede9523ceae784078db59332817220355d7`.
  The sealed suite checksum-set SHA-256 is
  `3455fe9c9c5a54b1f9cf239fa13d134e7a0ea2b37141363a150c3435db023be4`.
- The earlier exact-baseline run remains preserved as **FAIL**, not relabeled:
  on `a438a69...` it discovered and executed 947 tests, passed 945 and failed
  only the two stale independent `941` expectations. Its raw log SHA-256 is
  `fb6ffd8ffe7b32c8710f4d11f211c0f309a30766ed6c9a548c9b0452ba56379c`;
  startup was deliberately not run after that failure.
- Browser acceptance was executed at `a438a69...`, not at the test-only child:
  initial Chromium passed **72/72** assertions and restart Chromium passed
  **72/72**, with 38 requests and 38 responses per phase, exact artifact
  equality, and no external HTTP, WebSocket or unexpected network activity.
  Separate authenticated same-process HTTP probes covered pagination,
  no-match and recovery; they are not counted as Chromium assertions. The
  complete run took 1574.637s, including cold semantic replays of about
  489.951s and 490.516s; warmed sidecar requests took 0.158–0.248s.
  Acceptance-result SHA-256 is
  `7a92beb2113dceee2ace68322823173e8b0bbb450cd7707fa6c53d4f9864955a`.
- A complete tracked-file comparison binds that browser evidence to
  `62383f48...` without relabeling it as a new execution. Both commits contain
  388 tracked leaves; exactly the two authorized mode-100644 test files differ,
  with no addition, deletion, rename or mode change, and all other 386
  path/mode/blob records are identical. The filtered manifest SHA-256 is
  identical at both commits:
  `d9c9b97ab13d699fbee23e6eecc317d34720d812a3b890bdd8fcb9da0fc5aab2`.
- Retained authenticated source and result bytes were not regenerated. Their
  immutable identities remain input
  `f4f881df40ef5b7275a3ae2b15f3e7004e08e629916a40f71c651687abebe410`,
  projection `b200deb0b6fd0a2f1c133114bf6b3a6db1eccc7d6e44deaf738dcdd864c11ae4`,
  and workspace
  `c5a71f4798eb2ed3e948f2bbc20097151ad92199b3b72f30276992e8150f2968`.
  Exact artifacts remain coverage JSON 11,151,899 bytes / SHA-256
  `1919e2465f7fe8e559a940eb66f435d18dfcd06537df1accc75ac38098592982`,
  compact owner HTML 21,248,489 /
  `df8ffb0f4ff635c319eab5d848bb71808b68395e12a113e0ce4252d294bb668d`,
  owner CSV 24,717,127 /
  `0c4adf709cd18b68a64642df5fbaf1b6ab5083a274552a7b42f39164db594b55`,
  and projection JSON 230,669,882 /
  `f47e81ad868a8dfada60055e3a3ac9b61aebf9a733c28aacea4af910388d727b`.
- Final coverage is unchanged. Separately for H3, H10 and H17:
  **CALCULATED 1,365; BLOCKED 43; NOT_APPLICABLE 601; NOT_PROCESSED 0**.
  Numerical zero is a subset of CALCULATED: H3 **1,030**, H10 **813**, H17
  **768**. Supported eligibility is 1,365 exact current Variant IDs. The other
  644 are 600 created after the history start, one conservatively excluded on
  the first date because its retained creation timestamp has no timezone, and
  43 absent from reviewed creation evidence. No title, SKU or fuzzy match,
  guessed alias, invented pre-creation zero, trusted incoming, supplier
  calendar, price, pack or approval was introduced.
- The planned additive
  `private-v3-final-acceptance-PASS-62383f4-code-review-supplement` reconstructs
  the unpublished range from the exact last-delivered prerequisite
  `d6fce979059b4206573219b8839f6e62a5eef6f0` / tree
  `d161d71fa8c08146c1c70c4f9791e4df963a4e76` through the documentation-only
  successor. Sealing follows this documentation commit. To avoid a
  self-referential archive identity, its exact final byte size and SHA-256 must
  be recorded only in the adjacent external `.zip.sha256` and delivery
  response, not inside the ZIP. The large PRIVATE results archive is not being
  regenerated; it remains 790,053,924 bytes, SHA-256
  `015f6427b9865527f0ef42d031e726494e97fcaf72c092429781a98537b211ef`.
- Final cleanup removed the owned PostgreSQL root and left no owned suite,
  viewer, browser, Node/CDP, listener, test database, runtime secret or PID-file
  resource. The isolated worktree was clean before this documentation update;
  `procurement/docs/PHASE_STATUS.md` remains unchanged.
- All code, suite, startup, browser-attribution and cleanup validation gates are
  **PASS**. Overall bounded acceptance is deliberately not declared inside this
  pre-seal documentation commit; the delivery response may declare it only
  after archive reconstruction, manifest, checksum and ZIP integrity checks
  also pass. No operational database or Shopify write, mapping/price/pack
  approval, trusted incoming, DRAFT, PO/order, supplier contact, deployment,
  push, PR, merge, production release or purchasing authority was exercised or
  granted.
- Exact next authority boundary: owner acceptance, production approval and any
  real purchasing or release action remain separate and require new explicit
  authorization. No further runtime, data-capture or procurement action is
  authorized by this checkpoint.

### Private V3 final acceptance — INCOMPLETE / REAL BROWSER INITIAL TIMEOUT

- Authorization clock: T0 `2026-09-22T11:48:33Z`, packaging reserve
  `2026-09-22T15:03:33Z`, hard stop `2026-09-22T15:48:33Z`. Branch:
  `codex/private-v2-research-input`. Preserved material is
  `aebadb66744a72588005c7367a70fdd85dcc3c47` / tree
  `ced867f985ee463729fdeee686a6607baf5e078e`; preserved handoff is
  `996408b33218a2ba9cb32a7c8a061e4554e8dc1d` / tree
  `67fee7672880f2772714c77b6bea0cba15e77f02`. The two original
  validation-incomplete archives remain byte-unchanged: code SHA-256
  `d34d1a0fe4df22a9c0b1af78f150e92574710374aa5059429ecffd3babf6d2b7`
  (3,205,100 bytes) and PRIVATE SHA-256
  `015f6427b9865527f0ef42d031e726494e97fcaf72c092429781a98537b211ef`
  (790,053,924 bytes).
- Final retained research bytes were not regenerated. Their identities remain
  input `f4f881df40ef5b7275a3ae2b15f3e7004e08e629916a40f71c651687abebe410`,
  projection `b200deb0b6fd0a2f1c133114bf6b3a6db1eccc7d6e44deaf738dcdd864c11ae4`,
  and workspace `c5a71f4798eb2ed3e948f2bbc20097151ad92199b3b72f30276992e8150f2968`.
  Artifacts remain coverage JSON 11,151,899 bytes / SHA-256 `1919e246...`,
  compact HTML 21,248,489 / `df8ffb0f...`, CSV 24,717,127 / `0c4adf70...`,
  and projection JSON 230,669,882 / `f47e81ad...`.
- Commit `9e0b11f10a44004547816c475541fa8adbc7d538` / tree
  `ea014777249618a4e105659faf8806679db18378` made the demonstrated minimum
  V3-only correction that serves the sealed projection artifact bytes. On that
  exact commit the authoritative suite passed 941/941 with every abnormal
  counter zero in 1103.721s (wrapper 1128s), raw SHA-256
  `375405b23e3fa496a7297df10c66ca1fb0dcfe9560c96d74360dc8f9caee2ef7`;
  startup passed 10/10 in 0.003s, SHA-256 `6f1aee17904511979dbbb3f1f548c5fb00c5a00c523f88644ec27d2cdd758ae7`.
  A full-size authenticated probe then transferred the exact 230,669,882-byte
  projection twice with SHA-256 `f47e81ad...` in 0.215760s and 0.209630s.
- The first real browser attempt exposed an early unhandled page-load timeout.
  Commit `48d25b9bfdc4681f9fcd7dd651022cc296a98b38` / tree
  `c214c87f701ce3a9dc6eb732931526697c0b76a2` applies only a bounded page-load
  waiter correction; its browser-harness module passed 15/15 and independent
  review found no P0/P1/P2 issue. The required complete suite was **not rerun**
  on `48d25b9...` and no final-tip suite PASS is claimed.
- The canonical real run on `48d25b9...` started at
  `2026-09-22T14:34:29Z` and ended at `2026-09-22T14:57:55Z` with exit 1:
  the initial Node/CDP phase exceeded its bounded 300-second subprocess limit.
  It produced no browser result JSON and no downloads; restart was not reached.
  Exact inspection found that every page/filter GET still invokes the public
  filter boundary, which reruns the complete V3/V2 semantic validator over the
  already startup-validated, cached 230MB projection. This is a demonstrated
  P1 acceptance blocker. It was not changed after the packaging reserve began.
- Aggregate reconciliation of the immutable outputs passed. For each of
  H3/H10/H17: CALCULATED 1,365; BLOCKED 43; NOT_APPLICABLE 601;
  NOT_PROCESSED 0. Exact pre-display numerical-zero subsets are H3 1,030,
  H10 813, H17 768. Membership sets are identical across horizons. Eligibility
  is 73 parent plus 1,292 exact-ID pre-window Variants; the remaining reasons
  are 600 post-start creations, one conservative first-day/no-timezone record,
  and 43 exact IDs absent from reviewed creation evidence. No title/SKU/fuzzy
  match, guessed alias, invented zero, trusted incoming, supplier calendar,
  price, pack, or approval was introduced.
- Overall acceptance is **INCOMPLETE / NOT ACCEPTED**. The successful `9e0b11f`
  suite and transfer proof are preserved, but they do not substitute for a
  final-tip suite plus successful real Chromium initial/restart phases. No
  PRIVATE results replacement is issued because the immutable results did not
  change and every new browser download directory is empty; the original
  PRIVATE archive remains the result carrier. A small additive code/review
  supplement records the exact failures, reviews, hashes, and reconstruction.
- Cleanup after the failed run found a clean worktree before this documentation
  update, free loopback ports 18876/54171, and no owned viewer, audit, Uvicorn,
  Chromium, crashpad, Node, test-PostgreSQL, runtime-secret, or PID-file
  process/resource residue. `procurement/docs/PHASE_STATUS.md` remains unchanged.
- This remains DEVELOPMENT RESEARCH ONLY. No production DB or Shopify write,
  supplier mapping/price/pack approval, trusted incoming, DRAFT, PO/order,
  supplier contact, deployment, push, PR, merge, or purchasing authority was
  exercised or granted.
- Exact next authorization boundary: from the preserved checkpoint, implement
  only the reviewed app-internal cached-projection filter path while keeping the
  public validation boundary fail closed; independently review it; rerun the
  complete authoritative suite on that exact commit; then complete fresh real
  authenticated Chromium initial and restart phases with byte-equivalent
  downloads and cleanup proof. Do not claim PASS before all three gates finish.

### Saturday private real-data bridge — BOUNDED LOCAL MACHINE + BROWSER PASS / REAL PURCHASING BLOCKED

- The frozen parent remains commit
  `c1895ff5a63599bae57fd41de827b0665446682f`, tree
  `b8aec47caca38bb517603166b1b54b32909181f8`. The exact tested material child
  is `4919d643f8c49e2b788bda4e8ff95ef24a283c4b`, tree
  `e2b88e9a421d97359b7a0165c6dc88f1d97a541b`. The 18-commit range is local,
  linear and adds no migration, table or dependency. Closeout changes are a
  separate documentation-only child.
- The earlier V2 delta ZIP remains 1,998,197 bytes with SHA-256
  `d50c09b9809c269eb7e94596bf1892cfecfd6ea58b35e99607fd0757b8215337`.
  Fresh empty reconstruction recovered both `dd131602...` and `c1895ff5...`.
  The frozen-parent review still records findings 1/2/4/5 PASS and finding 3
  FAIL; the child fixes finding 3 without changing the parent. Claude/external
  review remains NOT ASSESSED.
- A content-addressed private intake validates the sealed A1 snapshot and the
  native read-only Shopify catalog/inventory and daily-sales captures. Variant
  ID is the only canonical join; supplier identities, packs, mappings and
  ladders remain unapproved hypotheses. Readback rehashes and rederives every
  source. No raw private evidence is in Git.
- Actual measured coverage is 2,009 current Variants, 1,995 A1-to-current
  joins, five A1 identities absent from the current catalog, 14 current
  Variants outside A1, and 84 complete sales days from 2026-06-27 through
  2026-09-18. The 9,431 raw rows cover 1,740 historical IDs; 1,436 join the
  current catalog and 304 historical IDs do not. The partial 2026-09-19 day is
  deliberately omitted.
- The shared zero-authority projection produces 2,009 coverage rows, 14,901
  research rows and a 2,009-row owner worksheet across eight supplier names.
  The HTML/CSV/JSON exports share the same bound projection. Exact ABC cohort
  membership, real forecast schedule/history, trusted incoming/open orders,
  approved packs/exclusions/margins/prices/fees/policy are absent, so forecast,
  ABC and purchasing economics are all correctly NOT RUN.
- Exact material validation passed **931/931** in 1229.597s with every abnormal
  counter zero; log SHA-256 is
  `04f8f26fc30e92c6433c1fbcdd517aa0803661e09fabb560f5364edf6ee9be4c`.
  Startup passed **10/10**. Fresh real-data Chromium passed **70/70** initial
  and **70/70** restart assertions, with 38 requests/responses per phase, no
  external HTTP/WebSocket activity, four fully guarded targets per phase and
  byte-identical exports. Acceptance-result SHA-256 is
  `d5704289d673ce088d8f1316e78a0a457f15d700d3c1c09fbe837127d18967eb`.
- Two read-only same-model reviewers found no P0-P2 issue at the exact material
  target or in the retained browser evidence. They are not external/Claude
  review. Both app/browser restarts, listeners and owned process trees stopped;
  runtime secrets and PID files were removed.
- This does not change the official production phase. No operational database,
  mapping/price/policy approval, selected offer, DRAFT, PO, Shopify write,
  supplier communication, deployment or order occurred. The exact evidence,
  artifact hashes, retained limitations, owner decision list and next boundary
  are in `docs/SATURDAY_REAL_DATA_BRIDGE_CLOSEOUT.md`.
- Exact next boundary: deliver the self-contained code/review transport and the
  separately labelled private offline-preview transport, then stop. Any private
  refresh, remote viewer access, real numerical evaluation or purchasing action
  requires new authorization.

### Development Forecast V2 five-finding remediation — BOUNDED SYNTHETIC MACHINE + STATIC REVIEW PASS / EXTERNAL REVIEW AND REAL USE BLOCKED

- The reviewed reconstruction remains frozen at commit
  `dd1316022c3e778963c84d818f79ce61f61f192a`, tree
  `cc98458065117be8850225099591acb60e48f469`. The separate isolated material
  child is commit `ac65b8fc3263834d1a4c91001330e227f14870bb`, tree
  `6bbb6bfbeade34771b6f95cc0bf3cc257c5d986d`. The range is five linear
  commits, 18 files and `+4482/-289`; the final closeout is documentation-only
  and is identified separately in the additive review archive.
- The new `development-forecast-v2` fixture/profile is registered separately
  from V1 and requires the exact server-owned profile, fixture, policy,
  schedule, database and runtime attestation tuple. Unknown, partial, mixed or
  hash-mismatched tuples refuse without fallback. Existing V1 policy, fixture,
  run and packet bytes are not relabeled or converted. No migration, table or
  dependency was added; the `procurement/db` tree remains
  `c6fd3e0459473ad479c106222a3b8d9746c0862a`.
- All five bounded findings are closed in the registered V2 path: forecast
  evidence is semantically rebound to baseline need and deterministic replay;
  incomplete ABC cohorts receive no letters; confidence thresholds are
  explicit policy inputs; the schedule resolves independent anchored review,
  submission and receipt opportunities; and 138 contiguous synthetic days
  support unchanged origin minima through H31. Southern proves an anchored
  H17 interval (2026-10-05 through start-of-day 2026-10-22); Western is the H3
  weekly control. Owner quantity edits remain separate immutable review facts.
- Exact material validation passed pure forecast **13/13**, launcher/fixture
  **15/15**, PostgreSQL service **13/13**, startup **10/10**, and the
  authoritative repository wrapper **845 discovered / 845 executed / 845
  passed** in 1180.378s, with every abnormal counter zero. The authoritative
  suite log SHA-256 is
  `a3205c1075393556d5de84df1a11b43dfe575bc85426f51350325194523be193`.
- Fresh Chromium on exact `ac65b8f...` passed **171 assertions**: 19 price, 86
  V2 workflow, and 22 each for source restart, distinct-cluster recovery and
  recovered restart. Browser actions created the decisions and run; nothing
  was precompleted. The result is two DRAFTs, three lines and a 14-member
  packet. Southern contributes $180; Western contributes $102 merchandise and
  one $7 below-minimum fee; grand merchandise is **$282**, fees **$7**, and
  DRAFT total **$289**. Variant 4003 remains blocked for missing selected-offer
  head and Variant 4004 freezes four loose units plus a `$3.00` fee before the
  unresolved-fee blocker.
- Recovery used distinct PostgreSQL system identifiers
  `7687385158040509340` and `7687385410796826131`; source and target durable
  state SHA-256 is identical:
  `32b0a4de9f37c554e69f76693ef4ede8c914dcbee93e0b7d4efd8bdf6db08f98`.
  Source restart, restore, recovered restart and terminal replay preserved the
  exact two CSVs and packet. The browser summary SHA-256 is
  `59e5cad333b05f172c86b3707c65e5cad5d5c38550579ac6274889b1b2d750b4`.
- Two read-only same-model reviewers inspected exact `ac65b8f...` and found no
  remaining P0-P2 issue. They did not run database/browser checks and are not
  external/Claude review. The first pre-final browser attempt remains an
  explicit diagnostic: it exposed an invalid V2 loose-fee fixture rather than
  being counted as evidence. The corrected V2-only history passed while V1
  fixture bytes and results stayed unchanged.
- Both demo databases, app instances and Chromium were stopped. A six-secret
  exact-value scan found zero matches in retained evidence; the exact isolated
  runtime roots, databases, backups and secrets were deleted. No owned
  listener/process remains.
- This remains fabricated synthetic internal-DRAFT evidence. UNKNOWN
  availability forces limited/LOW evidence; connected ABC lacks historical
  COGS; category shrinkage lacks a causal prior; nonzero lead variability
  refuses; real policy/data/backtesting, direct-SQL enforcement, production
  identity, owner access, native Shopify validation, deployment, PO release
  and orders remain blocked. The official production phase is unchanged.
  Exact evidence, hashes and the five-finding matrix are in
  `docs/DEVELOPMENT_FORECAST_V2_CLOSEOUT.md`.
- Exact next boundary: preserve the material commit plus documentation-only
  child, expose the additive V2 review archive for independent review, and
  stop. External acceptance or any real/default activation requires a new
  reviewed owner authorization.

### Wednesday development forecast-to-DRAFT — BOUNDED SYNTHETIC MACHINE + STATIC REVIEW PASS / OWNER AND REAL USE BLOCKED

- The protected prerequisite remains commit
  `fac9d55cb91728dba36207ffe93f2c93da369cf4`, tree
  `4def364ace5e438767413aff817278091ac93f69`. The isolated child is
  `codex/wednesday-demand-to-draft`. The exact tested implementation is commit
  `49c7b334ec958e6a03ca898e45aedf3163a9a3db`, tree
  `ffdbe27d1283c5f6da03dea259d914d3094fdd5c`. The prerequisite checkout and
  all remote refs were left unchanged. Any later closeout commit is
  documentation-only and is identified separately in the additive review
  transport.
- The original causal test failed at the actual missing connection on design
  child `de050824...`: importing `procurement_os.development_forecast` raised
  `ModuleNotFoundError`, so the frozen parent could not compute the required
  forecast -> protection -> need oracle. The retained raw causal-red SHA-256 is
  `d98fb64fab534e9d6744f359e656676e4c1b0c17333d02cb5bb5446d06a337f3`.
- The development-only engine now evaluates NAIVE, weekly seasonal-naive,
  damped ETS and TSB candidates with chronological, purchase-horizon rolling
  origins. CATEGORY_SHRINKAGE is explicitly `NOT_CONFIGURED` without a frozen
  causal category prior. GP-dollar ABC is implemented as a pure classifier,
  while the connected fixture reports `MISSING_HISTORICAL_COGS` and never uses
  current supplier price as historical cost. The policy, model evidence and
  exact frozen daily observations are hash-bound; manifest and packet
  validation deterministically rerun the planner.
- The synthetic policy uses an 84-day connected history, independent
  selection/calibration/evaluation regions, a 0.90 empirical full-horizon
  shortfall quantile and at least eight calibration origins. Protection is
  added exactly once. Any UNKNOWN availability makes protection
  `CALCULATED_LIMITED_AVAILABILITY` and confidence LOW. Nonzero lead-time
  variability refuses until a validated delivery-delay model exists.
  ONE_BOTTLE and ALLOCATED policies remain authoritative over forecast target
  arithmetic. These are fabricated development values, not approved Buffalo
  operating policy.
- Exact-target focused validation passed **19/19** in 36.618s (log SHA-256
  `82d999558709ac501a94031dfdbedd9dd8cf4d54701e8f2a0bf24e04418c0485`).
  The authoritative wrapper then passed **837 discovered / 837 executed / 837
  passed** in 1157.416s, with zero failures, errors, skips, expected failures or
  unexpected successes (log SHA-256
  `ecbb731fac57193e2c734d9df2229a1dbee73779cb6ecbbc15a73b276f1c519d`).
  Startup hardening passed **10/10** in 0.004s (log SHA-256
  `8cbc2321289aad482131291f1375331b42ef87afbd8e2b0aeabd20b734d71193`).
- Fresh real Chromium acceptance on exact `49c7b334...` passed **165
  assertions**: 19 price, 83 complete workflow, and 21 each for source restart,
  distinct-cluster recovery and recovered restart. Browser actions created the
  price confirmation/application, seven mapping decisions, five offer
  selections, four immutable review decisions and two blocker exclusions.
  The run reached `PACKET_BUILT` with two DRAFTs, three lines and three
  artifacts. Southern total was $90; Western merchandise was $102 plus one $7
  below-minimum fee for $109; grand merchandise was **$192**, fees **$7**, and
  DRAFT total **$199**. The packet has 14 members including
  `forecast-and-protection-evidence.json`.
- The connected forecast evidence contains four recommendation results with
  actual vendor-calendar horizons: Southern Variant 1001 uses 10 days and the
  three Western results use 3 days. Original model recommendations are frozen
  separately from owner review: 1001 was accepted at 3 cases; 4001 was edited
  from 1 to 2 cases; 4002 was accepted at 1 case; allocated 4005 was rejected
  at zero. Variant 4003 remained blocked for missing selected-offer head with no
  legacy fallback; 4004 remained blocked for unconfirmed positive loose-unit
  fee semantics. No model-accuracy or FVA uplift claim is made from this
  fabricated run.
- The populated V1 backup restored into a separate PostgreSQL 16 cluster with
  the same logical database name. Source and target system identifiers are
  distinct (`7687272298707398797` and `7687272544110264867`) while full durable
  state SHA-256 is identical:
  `31cca9cc6075a477718bf4a09c87d7a75e45dabd3a1c4ad8ed0d404cb33ffc8b`.
  Both vendor CSVs and the packet remained byte-identical through source
  restart, recovery, recovered restart and terminal replay. The exact-target
  acceptance summary SHA-256 is
  `325fffc5f135e25eacfc55d6e8c56e7d4937f810992a7f303e02f441ea3d7e25`.
- Two independent read-only same-model reviewers inspected exact
  `49c7b334...` after the final numerical/evidence corrections and reported no
  remaining P0, P1 or P2 finding. They did not execute tests or claim to be
  Claude/external review. The exact-target machine evidence above is the
  execution authority; owner acceptance and external independent review remain
  pending.
- The first browser attempt failed during PostgreSQL startup on a 124-byte
  Unix-socket path and never reached readiness. Its raw `pg_ctl` failure was
  preserved; the direct server diagnostic was not retained. Cleanup checks
  proved that no listener or owned process remained afterward. The accepted
  retry changed only the private work-root path, not source. Final independent
  evidence checks found no leaked secret; both databases, app servers and
  Chromium were stopped, and the exact temporary runtime was removed after
  verification.
- This is fabricated loopback-Linux, internal-DRAFT evidence only. It adds no
  migration/table, real price/mapping/forecast authority, deployment, Shopify
  action, PO release or order. Default/real paths remain inactive; a request
  cannot activate the feature. Direct-SQL enforcement, real historical COGS,
  real availability and forecast backtesting, approved service/XYZ/FVA policy,
  production identity/IdP, owner remote access, native Shopify CSV validation
  and every operational ordering gate remain blocked. The secondary real-input
  readiness analysis was **NOT RUN**.
- The original engineering window was observed at
  `2026-09-17T03:35:33.373323Z`; its validation reserve began
  `2026-09-17T09:35:33.373323Z` and hard stop was
  `2026-09-17T11:35:33.373323Z`. Later remediation/validation is reported at
  its actual time and is not represented as in-window work or an extension.
- Exact next boundary: preserve the tested material commit and its
  documentation-only closeout, expose the additive review package, and stop.
  Any real/default activation, real-data evaluation, policy approval, remote
  integration, deployment, Shopify write, PO release or order requires a new
  reviewed authorization and owner acceptance.

### Price-to-DRAFT acceptance follow-up — BOUNDED SYNTHETIC MACHINE + INDEPENDENT REVIEW PASS / OWNER USABILITY + REAL USE BLOCKED

- The frozen prerequisite remains commit
  `20dd65ad6e60f044bd25fbb92b46cca1f54d2357`, tree
  `3ebebd652a12f0dbbe45d0f4a330dd5c8f21d638`. The isolated follow-up branch is
  `codex/price-to-draft-acceptance-followup`. The exact machine-tested
  implementation is commit `450b55375fa97fa60535e2249d1cfddd5b838c5e`,
  tree `05ce96f32140e66c3089e856d220247d73b16904`. Claude's independently reviewed
  candidate is commit `85242ba6919093933fc7b684406493945cf14bba`, tree
  `2ede46ef2b3bba6e246fa81d3834ddb450bd3463`. The bounded regression test
  candidate is commit `369e5efc22ecd076d81d9a08b91c0686443981e5`, tree
  `1d7468c6549e6260e9ab36b4826e3dbe1b6d06e2`. The later closeout commit is
  documentation-only and is identified separately in the review transport.
- The owner accepted Claude's coordinated independent review at exact
  `85242ba...`. Claude independently executed or verified authoritative
  **823/823** with every abnormal counter zero, startup **10/10**,
  selected-offer **6/6**, synthetic-price **7/7**, actual browser/recovery
  **160/160**, distinct-cluster populated restore with byte-identical artifacts,
  and fresh cleanup checks. These remain Claude's results at that exact target;
  they are not relabeled as executions of the later follow-up.
- The bounded follow-up retains four specific review proofs without changing
  product behavior: A-1 selects a higher-ID, more-expensive offer through the
  actual mapping/selection/Monday path and freezes only its ladder; B-1 has two
  separate actual review-path negatives for each half-bound price-authority
  state while preserving lawful legacy success; C-2 freezes nonzero Available
  `2.0000` across two named locations and carries its time/run identity through
  actual stored CSV despite a later live value of `17`; C-1 documents that the
  below-minimum fee is already contained in aggregate `vendor_delivery_fee`.
- On exact `369e5ef...`, affected focused modules passed **113/113** in
  118.836s (log SHA-256
  `6b167b1a830d440314e3ec50c9190eded3078c56d5d7eceb808463d52bbcef9e`),
  the authoritative wrapper passed **827 discovered / 827 executed / 827
  passed** in 1029.822s with every abnormal counter zero (log SHA-256
  `69aa1938cd28ae3cc19b06b4d4916b7a9839ac3bfb251c09e03f8172b9c1cb4f`),
  and startup passed **10/10** in 0.003s (log SHA-256
  `5eef6e01d9377b779737bd712f324b0d67e4b63b4c371bee617609073ad34b47`).
  The stock case is a separate regression, not part of the prior 160 browser
  assertions; browser/recovery was not rerun for this test/documentation delta.
- Parent-to-test-commit changes are confined to tests, the sum-derived runner
  floors and one documentation file. `procurement/src`, `procurement/db` and
  `procurement/config` retain exact tree IDs
  `21466a109cf2faa387d1c7ceb083a625ba8acabb`,
  `c6fd3e0459473ad479c106222a3b8d9746c0862a` and
  `37fda861a54c6ab915ef97474e98f4e35b28fbf9`; runtime, migrations and
  configuration are byte-identical. The original causal-red raw log and
  original cleanup transcript remain absent and were not reconstructed.
- The required frozen-candidate suite was run before follow-up implementation.
  It discovered and executed all **823** registered tests, with **795 passes,
  0 failures and 32 errors** in 992.768s. The first error was the demonstrated
  compatibility defect: 013-only Monday fixtures lacked the nullable
  `run_price_snapshots.source_price_id` lineage columns added by migration 016,
  while shared review code selected those columns directly. The retained raw
  log SHA-256 is
  `d9e579c991e8a6a14faccb113d7f5989330fdf0dcca7ff738fb2f22a586940f0`.
  Its separately run startup validation passed **10/10**.
- The follow-up preserves the accepted price schema and Southern uploaded-book
  path. It adds one code-pinned synthetic V3 mapping packet and an additive
  multivendor fixture profile; it does not modify migrations or grant arbitrary
  fixture authority. Browser actions create seven mapping decisions and five
  selections. Six purposefully different purchasing inputs cover the selected
  Southern bottle, a Western retail multipack, a Western individual bottle,
  missing selection despite a usable legacy offer, a positive-loose-fee
  blocker, and an allocated/excluded item. Southern alone uses the uploaded
  replacement book; Western uses disclosed schema-valid pre-011 synthetic
  CURRENT rows. Northern remains an unaffected control.
- The final browser run passed **19 price + 81 multivendor + 20 source-restart
  + 20 restored + 20 restored-restart = 160 assertions**. It produced exactly
  two DRAFTs and three lines. Southern Variant 1001 was edited across its
  uploaded BREAK tier to 2 cases / $60 merchandise / $60 total. Western Variant
  4001 was edited across its 18-BT tier to 2 cases / $84; Variant 4002 was
  accepted at 1 case / $18. Western merchandise was $102, its $120 minimum had
  an $18 shortfall, and the $7 below-minimum fee was charged once, producing a
  $109 vendor total. Grand merchandise was **$162**, fees **$7**, and DRAFT
  total **$169**. Variant 4003 remained blocked for missing selected-offer head
  without legacy fallback; Variant 4004 remained blocked for unresolved
  positive loose-unit fee; Variant 4005 retained its zero-unit
  `ROUTINE_EXCLUDED` recommendation and was immutably rejected.
- New internal DRAFT CSV V2 lines and the review/DRAFT UI expose the run-bound
  captured Available quantity, timezone-aware capture time, source inventory
  snapshot-run ID, and canonical location-scope evidence. The accepted lines
  freeze Available `0.0000` at `2026-10-05T12:00:00+00:00`; they do not read a
  newer live quantity during export. Retired V1 runs keep the exact historical
  25-column CSV renderer and stored packet bytes.
- A supported populated V1 backup taken after DRAFT creation contains the exact
  database dump and four storage members. It restored into a new owned
  PostgreSQL 16 cluster using the same logical database name. Source and target
  system identifiers are distinct (`7685939127348653914` and
  `7685939307666866400`), while complete durable state SHA-256 is identical:
  `fa62374e234522f43bd948d59c1786863a1dee1ecec397597278abf8807f8101`.
  Authenticated restored and post-restart downloads preserved both vendor CSVs
  and the 13-member review packet byte-for-byte. Exact artifact SHA-256 values
  are `babbdab54dcbc7cec050d32abb6a64afa01a8497dc8eb9ea34ea17ccecd91c05`,
  `3efef523da9ebf30cb71df8b528ec914d6c1c2a5e9da4315a68dc0037aabc353`,
  and `60f35b489740a0a3f3533afd9c2479ff8a9dee3d54622d61de3882c5178c1598`;
  replay retained
  two POs, three lines and three artifacts without duplication. The V2
  pre-application backup remains a separate contract and was not used as the
  populated restore artifact.
- The final authoritative wrapper on exact `450b553...` passed **823 discovered
  / 823 executed / 823 passed** in 1032.763s. Failures, errors, skips, expected
  failures and unexpected successes were all zero. The retained log is
  `/home/runner/workspace/.ai-auth/codex/evidence/price-to-draft-final-validation-450b553-20260916T0130Z/full.log`
  with SHA-256
  `acbe37ac0f3c628e2035d1bdc6161116f3038d3bfd77c772f8506788c2280998`.
  Startup validation separately passed **10/10**, log SHA-256
  `b9c37738f7e36a218480772a37fa4a76f5531320ee39c8a363f9facbe1956630`.
- Chronology correction: the previous hard stop was
  `2026-09-15T11:15:34Z`; final source `20dd65ad...` at 07:54:24Z and accepted
  price-browser records around 07:55Z preceded it, but the prior recovery backup
  records `20260915T225242Z` and therefore occurred after that cutoff. The older
  statement that all recovery work completed before the cutoff was unsupported.
  The frozen archive and timestamps remain unchanged; no continuous work is
  inferred for the gap. This follow-up used a new observed window beginning
  `2026-09-15T23:53:21Z`, with implementation cutoff
  `2026-09-16T02:53:21Z` and hard stop `2026-09-16T03:53:21Z`.
- This is fabricated, loopback Linux, internal-DRAFT evidence only. It does not
  establish commercial data authority, production forecasting/policy readiness,
  deployment portability, native Shopify CSV acceptance, public/remote owner
  access, PO release or ordering. Direct-SQL selected-offer enforcement remains
  a known limitation. No remote, PR/CI, protected-checkout, deployment,
  operational database, Shopify, supplier or order action occurred. Claude's
  coordinated review is accepted for the exact synthetic candidate only; owner
  usability acceptance, commercial approval, deployment approval and real
  cutover remain absent.
- Exact next boundary: preserve the tested implementation and documentation-only
  closeout, expose one additive review transport, and stop. Any real/default
  activation, commercial inputs, remote integration, deployment, Shopify write,
  PO release or order requires separate design, review and owner authorization.

### Synthetic selected-offer consumption — BOUNDED SYNTHETIC PASS / REAL CUTOVER BLOCKED

- Work is isolated on `codex/mapping-monday-shadow-freeze`, based on owner-cited
  checkpoint `22ab1cf800963a6d99e65eb210d8cfb1bbec0abd`, tree
  `7c8da387d4e2b177dd3790763382247caa60914a`. The owner-approved bounded design
  is `docs/superpowers/specs/2026-09-14-synthetic-selected-offer-consumption-design.md`;
  its renewed implementation cutoff is `2026-09-15T01:29:54Z` and hard handoff
  is `2026-09-15T02:29:54Z`. The original Sunday 09:00 delivery and the first
  implementation window were missed; neither remains an active delivery date.
- The current local candidate connects one isolated, attested synthetic
  path: fabricated sealed supplier evidence -> human mapping approval ->
  separate routine SELECT -> selected active VERIFIED STANDARD offer -> that
  offer's independently seeded verified synthetic CURRENT BASE/BREAK ladder,
  pack and vendor fees -> existing inventory/demand calculation -> separate
  quantity review -> internal DRAFT -> existing 12-member frozen packet. With
  two otherwise eligible active STANDARD offers, the legacy resolver is
  deliberately ambiguous while the confirmed selected `SUP-001` offer alone
  produces the recommendation. Missing or changed selected lineage blocks the
  item; it never falls back to the usable legacy offer.
- The default/real-disabled path remains byte-shaped as before: it omits the
  selected contract and evidence, retains the legacy resolver, and does not
  change old run, DRAFT or packet bytes. No migration or table was added. All
  repository mapping, activation, recommendation-cutover and selected-input
  policy flags remain false. A distinct supervised local-only capability is
  re-attested against loopback PostgreSQL 16, exact roles/schema/contracts and
  an owned `_test` or marked `_demo` database. Request data and a stored run
  label cannot enable it.
- The focused causal test first failed at the intended baseline: with a valid
  confirmed selection and two eligible active STANDARD offers, the legacy path
  ignored the selection, emitted `EXACTLY_ONE_ACTIVE_STANDARD_OFFER_REQUIRED`
  and created zero recommendations. After implementation, all six new
  selected-offer tests pass, covering the causal BASE-to-BREAK chain,
  missing-head no-fallback, fresh-observer late rollback, late CLEAR refusal,
  held-lock typed refusal and malformed-manifest/deadline refusal. The affected
  modules passed **92/92**. Fresh owned-demo initialization and exact replay
  verification both passed with two offers and four legal pre-011 CURRENT
  price rows.
- The authoritative clean-source wrapper passed **816 discovered / 816
  executed / 816 passed** in 1049.228s, with zero failures, errors, skips,
  expected failures or unexpected successes. It ran against owned loopback
  PostgreSQL 16 at implementation commit
  `08be4a86b927999ddb7e8a48938deec787bf864e`, tree
  `7990fd45b48917c5c90168821ef1dbdd8e508a0b`; the retained log is
  `/home/runner/workspace/.ai-auth/codex/evidence/selected-offer-validation-08be4a8-20260915T004310Z/full.log`
  (SHA-256 `99fa95236f6cc03f346b92b0dfbef5036877aa6a5a0d5359ac07e9445c33ef8b`).
- The focused causal fixture independently freezes the selected source price
  IDs and run snapshot IDs, changes one reviewed line from one BASE-priced case
  to two BREAK-priced cases, carries the exact final tier through review, DRAFT
  reconciliation and packet evidence, and replays the run/DRAFT/packet without
  duplication. The separate fresh-demo/browser fixture expects `SUP-001` BASE
  `$12.00`, reviewed two-case BREAK merchandise `$19.00`, `$5.00` delivery fee
  and one `$24.00` internal DRAFT. Real loopback Chromium passed **160/160
  phase-one + 24/24 post-restart assertions**, with zero console/runtime
  errors and no request outside `127.0.0.1`. The evidence root is
  `/home/runner/workspace/.ai-auth/codex/evidence/selected-offer-browser-08be4a8-20260915T004135Z`;
  summary SHA-256 is
  `53f2ad15a8e501f05fec2f2d23ffae2ab554673e2c7838af8c3fe09a600a624e`,
  database-state digest is
  `30cfa94ccda17743c48c77441d78db1e4b1a149cbbdc1333fa3cc055c2a6b188`,
  and the 12-member review ZIP SHA-256 is
  `6355b8711ed762a000da75dc085d420735e4ca2d969c28d23d0540487d416c92`.
  Browser replay completed without duplication before restart; after restart,
  persisted state and both artifact re-fetches remained byte-identical.
- This is synthetic implementation permission, not real supplier-data or
  production activation. Direct SQL still lacks an independent trigger proving
  recommendation offer = selected head. Real supplier authority and price
  lifecycle, production identity/IdP, completed forecasting policy/FVA,
  Shopify integration, PO release and ordering remain blocked and outside this
  slice. No remote, PR/CI, protected checkout, deployment, operational database,
  Shopify, supplier communication, real mapping/price approval, PO release or
  order action occurred.
- Independent read-only review of the backend chain and the final six-line
  browser-auditor correction found no P0-P2 issue. The reviewer independently
  checked the 39-file browser inventory, 160+24 assertions, both artifact
  streams, packet membership, restart parity and database digest. This is a
  bounded machine/reviewer pass for the isolated synthetic service/UI
  connection; owner acceptance of the resulting evidence remains pending.
- Exact next boundary: stop this task, preserve the recoverable candidate and
  obtain owner acceptance of this checkpoint. Any real/default selected-offer
  consumption requires a separately reviewed design with independent database
  enforcement, real identity and approved real supplier/price inputs;
  deployment, Shopify writes, PO release and ordering remain separately
  unauthorized.

### Persistent-mapping strict-acceptance descendant — BOUNDED SYNTHETIC PASS / FULL GOAL INCOMPLETE

- The controlling code/test checkpoint is exact commit
  `46833b9bf47aeccc7fa0d98451136dffe6101e7c`, tree
  `93c514d937384663e1cceeddecc71c6bc19da858`, on isolated branch
  `codex/mapping-acceptance-hardening`. It is a seven-file descendant of the
  separately closed forecast-evidence checkpoint `5476268...`; the frozen
  Sunday checkout remains clean at `64d8f74...` / tree `6900194...`, and the
  protected connected checkout remains clean at `3a4704e...` / tree
  `1986bd8...`. There was no remote, main, PR/CI, connected-app, deployment,
  operational-database or Shopify mutation.
- All specification-named persistent-mapping acceptance clauses now have
  substantive executable proof: **39/39 PostgreSQL methods + 3/3 pure
  methods PASS** in exact canonical order. The closure covers exact migration
  replay and byte binding, failure atomicity, hostile schema/role topology,
  immutable evidence and provenance, null/absent semantics, mapping and
  selection idempotency/concurrency, stale-preview refusal, human-context
  binding, immutable operational contracts, zero-authority upgrade, commit
  uncertainty/recovery, and test-runner population enforcement. Independent
  post-implementation review found no P0-P2 finding. This is acceptance of the
  bounded foundation contract, not production or commercial readiness.
- The implementation now treats ambiguous connection-level or process
  exceptions observed from COMMIT as outcome-unknown, discards the dedicated
  connection and never blindly replays; retryable, unique-recovery and
  definitive database failures retain their separately typed paths. The
  migration runner independently rejects direct, inherited,
  transitive SET and mixed SET-to-INHERIT owner paths across schema, relation,
  column and function privileges, and its public entry point supports the
  reviewed staged maintenance-pair rotation without skipping installed
  application dependencies.
- Synthetic mapping packet V2 seals and persists explicit
  `NOT_APPROVED` / `NOT_IMPORT_READY` source authority and import states. It
  intentionally does not reinterpret or update preserved V1 demo rows; final
  validation used a new owned `_demo` database and separate private runtime.
  The accepted database contains exactly two V2 review batches/candidates,
  both still `NOT_APPROVED` and `NOT_IMPORT_READY`.
- Real Chromium on the clean exact implementation tree again passed **154
  phase-one + 23 post-restart assertions**. The browser exercised fabricated
  V2 intake, DEFER, exact existing-offer approval and separate shadow SELECT;
  retired the fixed unbuilt V1 forecast run; prepared/reviewed its V2
  replacement; separately confirmed a material quantity edit; built one
  internal DRAFT for `$20.02`; replayed it without duplication; then restarted
  the application and re-fetched the exact artifacts. There were zero non-DRAFT POs, Shopify
  calls, releases or persisted spoof actors. Export remains
  `INTERNAL_DRAFT_ONLY`; `SHOPIFY_PO_CSV_FORMAT_NOT_LIVE_VALIDATED`; no native
  Shopify import was attempted or proven.
- Mapping remains **SHADOW ONLY**. The accepted Monday recommendation did not
  consume the newly reviewed mapping selection: it continued to use the
  pre-seeded active STANDARD offer and CURRENT synthetic price. Selection
  activation, scoped price lifecycle and the selected-offer-to-recommendation
  cutover are disabled and unimplemented. Therefore this run does not prove a
  causal supplier-evidence-to-priced-recommendation production chain.
- Demand evidence remains the bounded emergency V2 correction. All 84 calendar
  days remain `UNKNOWN`; model selection/FVA is `NOT_VALIDATED`, classification
  and safety stock are `NOT_CALCULATED`, and stockout censoring is
  `EVIDENCE_UNAVAILABLE`. Demand-evidence SHA-256 is
  `8909585dcb7f294a8ca0aa32be9381e2a14ee8a988a70291ea6d852ba573d3e9`.
- Fresh post-commit machine validation passed: startup **10/10** in 0.004s;
  exact strict matrix **42/42** in 153.622s; affected set **195/195** in
  222.124s; and one authoritative wrapper **809 discovered / 809 executed /
  809 passed** in 996.897s on Python 3.13.11 and owned loopback PostgreSQL
  16.9. Failures, errors, skips, expected failures and unexpected successes
  were all zero. Each accepted invocation ran once with no automatic retry.
  One earlier pre-commit full-suite invocation was manually interrupted after
  review exposed the now-fixed public-runner maintenance-role transition; it
  produced no accepted result and is not counted.
- Browser durable-state SHA-256 is
  `a6a40b0a69e5d754c072b5ab0412f01dc63cbd1461dea726689100a5db0e8076`.
  Internal CSV and 12-member review ZIP SHA-256 values are
  `ba5bde4f4eeb4a9d78617944ab9785f853361d9051a71c4eafffaa06ed211f79`
  and
  `7459aff6bb9bc8b7ab8ccdcc0a9694cb5e74a8082042d13a1a2a8686abba3b28`.
  A real backup from `buffalo_mapping_46833b9_candidate_demo` restored into
  new empty `buffalo_mapping_46833b9_restore_demo`; complete relation/sequence
  state and both storage artifacts matched the same state evidence. Manifest,
  database-dump and storage-archive SHA-256 values are respectively
  `080b31d850923c90c732fd5a0b4d1242c34bfc97ae9477d2bdb7c31b2f938161`,
  `1a435b81e71424a52bceba8ad90f5d77a004f3c3b9c086b6a000cc3fdc2382a4`
  and
  `f3e425ba4fe8e16dd453396e36e1f8d2ed20431499e7df0090c6991941aad292`.
  Restored initializer replay returned `initialized:false`.
- Exact accepted evidence roots are
  `/home/runner/workspace/.ai-auth/codex/evidence/mapping-acceptance-validation-46833b9-20260914T010139Z`
  and
  `/home/runner/workspace/.ai-auth/codex/evidence/mapping-acceptance-browser-46833b9-final-20260914T012845Z`.
  Startup/matrix/affected/full log SHA-256 values are
  `8cbc2321...`, `dc3f0d39...`, `5d8e2668...` and `29f02744...`;
  `ACCEPTANCE_SUMMARY.json` SHA-256 is `e37285d1...`; the independent recovery
  record is `RECOVERY_VERIFICATION.txt`. The backup manifest is under
  `/home/runner/workspace/.ai-auth/codex/mapping-acceptance-46833b9-runtime/backups/candidate-20260914T012928Z/manifest.json`.
- The fabricated gate snapshot remains non-transferable:
  `CATALOG_SYNC`, `SALES_BACKFILL`, `INVENTORY_HISTORY`,
  `OPEN_PO_RECONCILIATION`, global `VENDOR_RULES` and one-vendor
  `VENDOR_RULES` were PASS; `MAPPING_INTEGRITY` and `PRICE_COVERAGE` were WARN.
  PO generation remained separately masked BLOCKED for
  `SYNTHETIC DEMO / INTERNAL DRAFT ONLY`; these values grant no commercial or
  production readiness.
- Current states are `LOCAL_END_TO_END = PASS` for the bounded synthetic
  descendant; `PERSISTENT_MAPPING_39_PLUS_3 = PASS` for the reviewed foundation;
  `MAPPING_TO_MONDAY_CUTOVER = NOT_IMPLEMENTED`; `COMMERCIAL_DATA_READINESS =
  NOT_APPROVED`; `PRODUCTION_RELEASE = BLOCKED`; `FULL_PRODUCT_REQUIREMENTS =
  PARTIAL / INCOMPLETE`; and `GOAL = INCOMPLETE`.
- The planned supplemental transport destination is
  `/home/runner/workspace/.ai-auth/codex/artifacts/Buffalo_Mapping_Acceptance_Hardening_Candidate_20260914.zip`.
  It is not assembled at this documentation checkpoint. Once assembled, use
  it only after verifying its separately reported outer SHA-256 and enclosed
  recursive `SHA256SUMS`.
- Exact next authorization boundary: local transport assembly and owner review
  may complete without changing runtime behavior. Any mapping activation,
  selected-offer recommendation cutover, scoped CURRENT-price lifecycle,
  supplier/data authority, model/FVA/protection policy, DRAFT supersession,
  remote integration, CI, deployment, Shopify action, PO release or real order
  requires a separately reviewed design and explicit authority. The most
  dependency-correct product slice is a reviewed shadow comparison/freeze of
  selection-versus-legacy recommendation inputs; it must not silently activate
  or alter order quantities.
- The browser/Uvicorn processes are stopped and no public preview or tunnel
  exists. Same-host restart instructions are in
  `docs/SUNDAY_PURCHASING_ACCEPTANCE.md`. Generated secret values remain only
  in the private mode-0600 files beneath the mode-0700 runtime root and are
  excluded from source, evidence prose and the planned transport.

### Prior forecast-evidence correction checkpoint — FROZEN PARENT / SUPERSEDED AS CURRENT CHECKPOINT

The section below is retained as historical evidence for the separately closed
`5476268...` checkpoint. Statements of “current” and “next” within it describe
that earlier checkpoint; the strict-acceptance entry above is controlling.

- The controlling current checkpoint is exact code/test commit
  `1729647f0ea46a147cd33fd6d8f33e8914cbcfac`, tree
  `315389603f3618cddfd95f748d131e3f6ba719b9`, on isolated branch
  `codex/forecast-evidence-correction`. It descends from the separately frozen
  Sunday package at `64d8f74ef0d01b87fe96a4c1972faf2dcc702375`
  without modifying that checkout or transport. The protected connected
  checkout remains clean at `3a4704e...` / tree `1986bd8...`; no remote, main,
  PR/CI, connected-app, deployment, operational-database or Shopify state
  changed.
- The correction removes the unsupported conversion of a point-in-time
  inventory zero/positive quantity or positive sale into a whole-day
  `STOCKOUT`/`IN_STOCK` fact. New emergency runs use
  `EMERGENCY_TRANSPARENT_V2`; their 84-day calendar, normalized sales
  authority, signed raw 7/14/28 windows, point-in-time snapshot groups and
  `UNKNOWN` availability states are frozen before fingerprinting and persist
  identically in the run manifest, forecast diagnostics, recommendation
  metrics and packet JSON.
- The slice does not invent forecasting policy. Demand regime, selected model,
  ABC, XYZ, in-stock velocity and safety stock remain `NULL`; model selection
  is `NOT_VALIDATED`, classification/safety stock are `NOT_CALCULATED`, and
  stockout censoring is `EVIDENCE_UNAVAILABLE`. Full model backtests/FVA,
  empirical service-level protection, event/analog policy and commercial
  source authority remain incomplete.
- Checksum-pinned post-mapping migration 015 provides the guarded V1-to-V2
  lifecycle. Active unbuilt V1 runs are read-only and return
  `FORECAST_METHOD_RETIRED_REPREPARATION_REQUIRED`; an authenticated preview
  and exact confirmation can append one retirement event plus one protected
  audit and change only run status/stage to `FAILED`. New/changed V1
  analysis/input, review, exception and PO/line records are blocked at the
  database boundary. The sole child-write exception is the exact append-only
  packet event/artifact insertion needed to package an already-built V1 DRAFT;
  that DRAFT otherwise remains immutable, downloadable and packet-replayable,
  cannot use retirement, and has no same-day supersession path.
- Real Chromium on the clean exact tree passed **154 phase-one + 23
  post-restart assertions**. It retired fixed synthetic V1 run
  `00000000-0000-4000-8000-000000000901`, prepared a V2 replacement, retained
  two point-in-time rows while keeping all 84 days `UNKNOWN`, exercised the
  existing mapping/selection and mixed eligible/blocked review flow, built one
  internal DRAFT for `$20.02`, downloaded/re-fetched exact artifacts and
  replayed after restart. There were zero non-DRAFT POs, Shopify calls,
  releases or persisted spoof actors. Export remains `INTERNAL_DRAFT_ONLY` and
  `SHOPIFY_PO_CSV_FORMAT_NOT_LIVE_VALIDATED`; no native Shopify import was
  attempted or proven.
- Browser durable-state SHA-256 is
  `4f4a641815e396ae812938d1336f6688ec703d5ebea9d993e87891a9ce6452a5`;
  demand-evidence SHA-256 is
  `58d25db7a6dcf1177be637e62a683bf4f5b8d9174ebf89b8b2a63fa1f0ab332c`;
  internal CSV and review ZIP SHA-256 values are `82c4318d...` and
  `e5224953...`.
- Offline lock verification resolved 22 packages. Startup passed **10/10**;
  the exact affected set passed **185/185** in 144.964 seconds; and one final
  authoritative DB-reaching run passed **809 discovered / 809 executed / 809
  passed** in 871.428 seconds on Python 3.13.11 and owned loopback PostgreSQL
  16.9. All abnormal counters were zero; each accepted suite invocation ran
  once, with no automatic retry.
- A real backup from `buffalo_forecast_1729647_candidate_demo` restored into
  new empty `buffalo_forecast_1729647_restore_demo`. The complete database
  relation/sequence state matched exact `4f4a6418...`; restored storage bytes
  independently matched the manifest entries and artifact hashes
  `82c4318d...` / `e5224953...`. Manifest SHA-256 is `cafe2e7c...`; dump and
  storage archive hashes are `74c6a7f6...` and `4da1dae9...`.
- The first pre-final restore rehearsal correctly refused a catalog mismatch
  caused by PostgreSQL's semantically equivalent dump/restore rendering of
  function search paths and non-semantic trigger parse locations. No restored
  state was accepted. Commit `1729647...` narrowly canonicalizes those two
  reviewed representations while retaining and hashing complete semantic
  definitions. It accepts only exact legacy/current metadata provenance and
  still requires the live catalog to recompute to `2fafe14a...` before and
  after its SQL assertion. Independent review found no P0-P2 issue; semantic
  search-path and trigger-operator tamper cases refuse. A final read-only
  source/restored preflight record is retained as
  `retirement-catalog-preflight.json`, SHA-256
  `3953c77e8226148191cea69684d0808c48e7da669f358ef4fa0b1bb98327d8ac`.
- Three correction-specific setup attempts are preserved separately and are not
  accepted workflow/test runs. Browser setup root
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-forecast-browser-f2bdd16-final-20260913T174500Z`
  stopped before server/workflow startup because the launcher interpreter lacked
  Psycopg; its `server.log` SHA-256 is
  `203a64b3eade7c17af6b34bf363b863b559a52f7afd9acf78b8adc193520d78e`.
  Pre-final validation root
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-forecast-validation-450b485-20260913T175921Z`
  retains a wrong-directory startup discovery with zero tests (log SHA-256
  `e70fec2825d9bf206d27463a792768195039599cb39bcca66339f47283f84cce`)
  and an offline full-suite setup that stopped with zero tests because the
  download cache was unavailable (log SHA-256
  `cb01aa23224e1abf899cd8d117516e352c717a0b6976743d610ddb4b8aface0e`).
- Exact evidence roots are
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-forecast-browser-1729647-final-20260913T185846Z`
  (summary SHA-256 `dc044c16...`) and
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-forecast-validation-1729647-20260913T183822Z`
  (startup/focused/full log SHA-256 values `6f1aee17...`, `d0075506...`,
  `bd091a97...`). Recovery manifest is under
  `/home/runner/workspace/.ai-auth/codex/sunday-forecast-1729647-runtime/backups/candidate-20260913T190000Z/manifest.json`.
  The planned owner transport destination is
  `/home/runner/workspace/.ai-auth/codex/artifacts/Buffalo_Forecast_Evidence_Candidate_20260913.zip`
  and is not yet assembled at this documentation checkpoint. Once assembled,
  it must be checked against its separately reported SHA-256 plus enclosed
  recursive `SHA256SUMS` before use.
- Conservative mapping evidence remains unchanged: all 42 named methods are
  green, but only PG rows 7, 11, 34 and 39 were previously accepted as full
  strict clauses. Do not convert registration/execution into a full 39+3
  acceptance claim.
- Current states: `LOCAL_END_TO_END = PASS` for this bounded synthetic
  descendant; `DEMAND_EVIDENCE_CORRECTION = PASS` for emergency V2;
  `COMMERCIAL_DATA_READINESS = NOT_APPROVED`; `PRODUCTION_RELEASE = BLOCKED`;
  `FULL_PRODUCT_REQUIREMENTS = PARTIAL / INCOMPLETE`; `GOAL = INCOMPLETE`.
- The synthetic demo's canonical gate snapshot was `CATALOG_SYNC = PASS`,
  `SALES_BACKFILL = PASS`, `INVENTORY_HISTORY = PASS`,
  `OPEN_PO_RECONCILIATION = PASS`, global and one-vendor `VENDOR_RULES = PASS`,
  `MAPPING_INTEGRITY = WARN`, and `PRICE_COVERAGE = WARN`. These are fabricated,
  non-transferable demo facts; the operational projection remained
  `PO generation = BLOCKED — SYNTHETIC DEMO / INTERNAL DRAFT ONLY` and grants
  no commercial or production readiness.
- Exact next boundary: after assembly, owner/external review of the frozen
  transport, then
  owner decisions for a provenance-bearing full-day availability source and
  missing forecasting parameters. Private-real sources, model/FVA/protection,
  scoped price lifecycle, DRAFT supersession, strategic economics and browser
  breadth must close before any full-product claim. Remote integration, CI,
  deployment and every Shopify/PO/order action require separate authority.
- Same-host restart/launch commands and exact limitations are in
  `docs/SUNDAY_PURCHASING_ACCEPTANCE.md`. The browser/Uvicorn processes were
  stopped; no public preview or tunnel exists. Candidate secrets remain only
  in the mode-0600 files under the private mode-0700 runtime root and are not
  included in source, evidence prose or the planned transport.

### Prior Sunday local purchasing candidate — FROZEN PARENT / SUPERSEDED AS CURRENT CHECKPOINT

The section below is retained as historical evidence for the separately frozen
`64d8f74...` parent package. The forecast-evidence correction entry above is the
controlling current boundary.

- Under contract `BUFFALO-SATURDAY-PURCHASING-COMPLETION-2026-09-12`, work
  preserved reader/QA I0 `5f86eee6...`, reviewed merge-hook safety
  `9cbbf368...`, reviewed persistent-mapping design `b0c8d3fe...`, and the
  separately packaged Wright correction `e0bd6ce6...`. Work was isolated from
  base `f4f376442b8d019bd2418d74bb8766d0739c73f4` on branch
  `codex/sunday-purchasing-release-candidate`, with no remotes, disabled hooks
  and disabled default push. The protected connected checkout remained clean
  at `3a4704e...` / tree `1986bd8...`.
- Exact code/test candidate
  `802efc8147693d0de65d5636a0c1607364b5dd4f`, tree
  `843959cd3598eba12c6899bb1a003fad6a1e1003`, implements the reviewed
  persistent-mapping foundation and its provisional migration 014, fabricated
  package intake, append-only mapping/rejection/selection services, a
  loopback-only named-session/CSRF boundary, server-paged mapping UI, the
  existing Monday review/DRAFT flow, synthetic initialization, a supervised
  launcher, real same-host backup/restore, and a two-phase Chromium auditor.
  All mapping read/write flags remain server-enforced; activation, selected-
  offer recommendation cutover and policy mapping remain disabled.
  `802efc8...` descends from the previously tested `6ebe829...` checkpoint and
  adds top-level `TEST DATA — NOT FOR ORDERING`, `SYNTHETIC_DEMO` and explicit
  fabricated-authoritative-format disclosure to standalone mapping evidence;
  it grants no new authority.
- A stale launcher catalog binding was exposed by the first browser database
  preflight: migration marker/contract were exact, but the pinned catalog
  signature was an older `98f6...` value. It was corrected to the installed
  and freshly recomputed `5a9fff00...` value, pinned by the existing unit
  method, focused-tested, and independently re-reviewed. A second preflight
  stopped before server/browser startup because the scrubbed PATH omitted the
  installed Chromium/Node locations. Both failed roots are preserved as setup
  evidence; neither performed an acceptance run.
- The accepted real browser run is bound to exact commit/tree above and
  reverified a clean all-files validation clone at completion. Phase one passed 126
  assertions and phase two passed 23 assertions after a real application
  process restart. It used only fabricated owner-demo data on PostgreSQL 16.9
  at `127.0.0.1`; runtime/UI/API responses were conspicuously
  `TEST DATA — NOT FOR ORDERING` and masked operational PO authority while
  preserving canonical diagnostic facts separately.
- Observed durable effects were exactly two review batches/candidates, a DEFER
  and a LINKED_EXISTING APPROVE decision, one separate SELECT event/head with
  shadow `MATCH`, one Monday run, one eligible recommendation, one still-OPEN
  blocked variant with a RUN_ONLY exclusion, one MATERIAL edit confirmation,
  and one internal DRAFT/line for Synthetic Southern. The DRAFT was two cases
  / 12 units with merchandise and PO totals of `$20.02`. There were zero
  non-DRAFT POs, zero persisted spoof-actor rows, zero Shopify calls and no
  release action.
- Downloaded artifact hashes were
  `7924b9a999a6a70a295b6589764e6a2d28d1511c6ee43fe485461ede6af015ea`
  for the internal CSV and
  `68c53a5c05a01b317e4a30a935a083a13a4bbc655d2aba72e7e2d3ce3a49c00f`
  for the 12-member review ZIP. Both were re-fetched and hash-verified after
  restart. Two separate mapping-evidence JSON downloads remained metadata-only
  and review-only, and each carries an explicit top-level synthetic safety
  label and fabricated-source disclosure. Export remains
  `INTERNAL_DRAFT_ONLY` with
  `SHOPIFY_PO_CSV_FORMAT_NOT_LIVE_VALIDATED`; no native Shopify import was
  attempted or proven.
- A real PostgreSQL custom-format dump and private storage archive were created
  with sessions/secrets excluded, then restored into a new empty owned
  `buffalo_802efc8_restore_demo` database. The complete relation and sequence
  inventories, stored artifact bytes and durable state matched exact SHA-256
  `80ffbb0786cb748e58167e4963f13b19764b1eda847068a0d331f7b3496e9fbb`
  before backup and after restore. This is same-host recovery evidence, not an
  off-host or host-replacement backup claim.
- Cached `uv 0.12.3` validated the lock (`Resolved 22 packages`). The executed
  Python 3.13.11 environment's five direct project dependencies match the lock.
  Startup hardening passed **10/10**; the final focused set passed **77/77** in
  67.188 seconds; and one authoritative run against owned loopback PostgreSQL
  16.9 passed **788 discovered / 788 executed / 788 passed** in 827.302 seconds.
  Failures, errors, skips, expected failures and unexpected successes were all
  zero. Two preserved setup attempts ran zero tests: offline `uv run` lacked a
  cached HTTPX wheel and isolated repository `.venv` lacked Psycopg. The
  final lock-check setup also stopped before resolution because the scrubbed
  PATH omitted Python 3.13. The accepted runs used the already-installed
  dependency-matching interpreter under `env -i`; there was no network
  fallback, CI run or automatic CI retry, and the accepted DB-reaching complete
  suite ran once.
- Complete-suite fixture teardown removed the shared owned-cluster synthetic
  SET-role membership. Only the exact reviewed SET-only
  `qa_release_login` to `qa_mapping_owner` edge was restored; a final read-only
  connection re-proved session/effective role, database, loopback PG16 and the
  unchanged `80ffbb07...` durable-state hash. No production role changed.
- Accepted browser evidence is under
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-purchasing-browser-802efc8-final-20260913T102200Z`;
  its summary SHA-256 is `f941ce3bb9bc0c35b608964eb62a9f06faaebc6954421da809084002c4836dd1`.
  Accepted focused/startup/full logs are under
  `/home/runner/workspace/.ai-auth/codex/evidence/sunday-purchasing-validation-802efc8-20260913T102300Z`
  with focused/startup/full SHA-256 values `48531a2b...`, `8cbc2321...` and
  `722fc32e...`. Backup manifest SHA-256
  is `cd29779b...` under the private runtime backup
  directory. Transport copies and complete hashes are recorded in the
  owner-facing artifact index. The final transport is
  `/home/runner/workspace/.ai-auth/codex/artifacts/Buffalo_Sunday_Purchasing_Candidate_20260913.zip`,
  exposed through the final Codex file link.
- The 39 named PostgreSQL mapping methods plus three pure methods all execute
  green, and independent review found no production source defect in the final
  mapping fixes. However, independent strict clause review accepts only
  PostgreSQL rows 7, 11, 34 and 39 as full PASS; the other 35 PostgreSQL rows
  and pure P1–P3 remain PARTIAL. Do not describe 42 green methods as execution
  of every clause in the reviewed 39+3 matrix.
- Browser scope was deliberately narrow: one regular vendor/offer/price, one
  eligible and one blocked variant. Private V5/S1 inputs, corrupted package
  cases, mapping breadth/concurrent browser actions, price-book/vendor-rule
  mutations, CURRENT/FUTURE/carry/deal cases, full forecast portfolio,
  one-bottle/receipt cases, BT/CS/assortment/combo and multi-vendor scenarios
  were not all browser-run. The implementation still identifies its forecast
  as `EMERGENCY_TRANSPARENT_V1`; model-selection/FVA and full ABC/XYZ/seasonal
  strategy remain incomplete, strategic buying stays evidence-only, and
  immutable same-day DRAFT supersession is not implemented.
- Final status is therefore: `LOCAL_END_TO_END = PASS` for the bounded
  synthetic vertical; `COMMERCIAL_DATA_READINESS = NOT_APPROVED`;
  `PRODUCTION_RELEASE = BLOCKED`;
  `FULL_PRODUCT_REQUIREMENTS = PARTIAL / INCOMPLETE`; and
  `GOAL = INCOMPLETE`. No main/remote ref, PR, GitHub Actions run,
  connected-app file, Replit setting, deployment, publication, operational DB, Shopify,
  supplier, price activation, PO release or real order changed.
- Exact next boundary: owner/external review of the frozen transport and matrix
  gaps; then physically separate private-real source review and fresh real
  catalog/sales/inventory/incoming/vendor/mapping/price evidence. Close forecast,
  price lifecycle, supersession and missing browser scenarios before claiming
  the full product. Remote integration, CI, receiver installation, deployment
  and any Shopify/order action each require later explicit authorization.
- Launchability is local-only. With the preserved/restored owned PostgreSQL 16
  demo database running, use the exact `serve` command and private runtime root
  recorded in `docs/SUNDAY_PURCHASING_ACCEPTANCE.md`, then browse on the same
  host at `http://127.0.0.1:8765/`. The acceptance server was stopped; no
  public preview or tunnel remains. The owned loopback PostgreSQL cluster was
  stopped after final launchability readback; its private host-local data root
  remains for the recorded restart command.

### Overnight PR #23 CI and prospective reader/QA integration — HOSTED GREEN / LOCAL GREEN / NOT MERGED

- Under contract `BUFFALO-OVERNIGHT-PR23-INTEGRATION-EXTRACTION-01`, PR #23's
  source was advanced once by ordinary fast-forward from exact `ec71fe9c` to
  the reviewed correction `48e0e2e832fbfd9f45877923eeaba64c9294b0b0`.
  Exact `main` remained `f308ac666a2377f540e528bc873463daecc20cf8`;
  the PR remains draft and unmerged.
- The sole fresh pull-request run is `34667397483`, attempt `1`, job
  `103481989320`. GitHub reports the run, job, lock/install, startup, complete
  Procurement suite, post steps, and job completion all `success` at source
  head `48e0e2e`. The corresponding live pull merge ref is
  `66ec83c92b5bf5eae461f4a9bcacca5ef62dfe05`, with ordered parents exact main
  then exact source and tree `b181c02d1d0ffbabc2142c7cf91d146e00f272f4`,
  identical to the reviewed source tree.
- The hosted run-log archive is not public: its endpoint returned HTTP 403 and
  the public job page requires sign-in. Therefore the raw hosted log and its
  printed `602/602` summary were not independently retained. The exact tree's
  reviewed/static population is 602 and its fail-closed runner cannot return
  success with a skip or abnormal result; this is stronger than a badge-only
  observation but retains the raw-log limitation. No rerun was requested.
- A push-disabled private scratch clone produced prospective merge I0
  `99d77b46555a3b1204dfda93907090e0f28dca26`, tree
  `190722472a0e198200321bf063349dcce1f214f2`, with ordered parents exact
  correction `48e0e2e...` then full supplier-reader/QA head `a49f4d1...`.
  The latter includes the complete reviewed reader/follow-up ancestry through
  `a056e111...`; no intermediate commits were separately cherry-picked.
- The only textual conflicts were `docs/CODEX_HANDOFF.md` and
  `procurement/tools/run_tests.py`. Resolution retained both handoff histories,
  all server-address safety logic, all prior module floors, the five supplier
  module floors `30/9/15/29/16`, Monday `54`, Phase 4 corrective `70`, runner
  `24`, and the sum-derived global floor. One integration-only QA assertion was
  mechanically changed from its branch population `686` to the independently
  discovered union `701`; no test was removed or weakened.
- Exact I0 validation used Python 3.13.11, pinned `uv 0.12.3`, and the exact
  digest-pinned PostgreSQL 16 image on owned host networking. Startup passed
  `10/10`; runner plus supplier focus passed `123/123`; Monday passed `54/54`;
  static discovery registered exactly `38/38` modules at `701/701`; and the
  single authoritative full run passed **701 discovered / 701 executed / 701
  passed** in 766.975 seconds. Failures, errors, skips, expected failures, and
  unexpected successes were all zero. Client and server addresses were
  `127.0.0.1`, `monday_synthetic_ready` was verified before fixture DDL, and
  the owned PostgreSQL container was removed successfully.
- Bounded independent static review returned mechanical/code **PASS** with no
  P0/P1 finding. Its sole P2 requested this exact current entry and a formatting
  correction, now applied in this later documentation-only handoff.
- I0 is a **PROSPECTIVE / NOT_MAIN / NOT_GITHUB_CI combined candidate**. It is
  not a release, persistent-mapping implementation, approval, or operational
  authority. The next in-scope action is local started-server/Chromium
  acceptance on this exact combined code, followed separately by the bounded
  offline Wright extraction prototype. No main merge, deployment, PR creation,
  additional Actions run, production/Shopify connection, mapping or price
  approval, supplier action, CURRENT activation, or order is authorized.
### Automatic merge-hook safety remediation — LOCAL TESTED CANDIDATE / NOT INSTALLED OR PUSHED

- The owner accepted the earlier deployment-isolation STOP and authorized one
  narrow local remediation. The original request is 5,124 bytes / SHA-256
  `bc9fc9b2ac933c70acc353c00cc1be6530b8f67693d3a9f4414c171484c05cfd`;
  consolidated steering is 20,571 bytes / SHA-256
  `3b6a79e21a4615b0a9088c6bfb0fd2ee7b6ad060e8e6d2e06cc72feabba65598`.
- Work used a separate plain scratch clone on
  `codex/merge-hook-safety-remediation`, created exactly from
  `48e0e2e832fbfd9f45877923eeaba64c9294b0b0`, tree
  `b181c02d1d0ffbabc2142c7cf91d146e00f272f4`. The clone has independent Git
  metadata, no remotes, `remote.pushDefault=disabled`, and an empty private
  `core.hooksPath`. The connected checkout's files, HEAD `3a4704e...`, and tree
  `1986bd8...` remained clean and unchanged. Final reconciliation nevertheless
  found that its local branch label had been switched at
  `2026-09-12T22:55:08Z` from
  `codex/wright-description-scope-remediation` to
  `codex/wright-structural-scope-remediation`; both local labels point to the
  same commit. This Git-metadata switch was an isolation-process deviation. It
  was not silently reversed and caused no file, commit, remote-ref, sync,
  restart, or candidate-installation change.
- Exact implementation commit
  `9befc0d280896f3f57f4fa482923120ae1163c79`, tree
  `7da5a685485a02054788918cf9f301fd18ea789f`, has the required base as its
  sole parent. It changes only `.replit`, `scripts/post-merge.sh`,
  `procurement/tests/test_automatic_merge_safety.py`, and the new exact module
  floor in `procurement/tools/run_tests.py`; this handoff is the fifth and only
  documentation path in the complete candidate.
- `.replit` removes only the four-line top-level `[postMerge]` stanza and its
  separator. The resulting valid TOML is 1,017 bytes / SHA-256
  `651f3048271498471335f90dac914d6fb125a38a28f73d28dd5703a03f963814`;
  all deployment build/postBuild, run workflows, agent, Nix, and comments are
  byte-identical. The retained compatibility script is executable mode 0755,
  SHA-256 `a24b2fe99208c420037a19d7bb0d17b434b7dcb846f20bb4eada339fc8fe5e1e`,
  and contains only `/bin/sh`, literal `printf` of `Automatic post-merge
  actions are disabled.`, and `exit 0`. It performs and claims no install,
  migration, database, network, application, deployment, or forwarded action.
- Ten new stdlib tests pin the exact TOML transformation, exact script bytes
  and mode, absence of any repository workflow reference, and direct
  invocation under constructed empty/synthetic environments. Missing, empty,
  and synthetic `DATABASE_URL`, hostile extra arguments, `ENV`/`BASH_ENV`, and
  repeated calls all return the same fixed output; fake package, database,
  network, application, and deployment executables never run, and synthetic
  secret-like values never appear. Focused result: **10/10 PASS** in 0.030
  seconds. `test_automatic_merge_safety.py: 10` is registered while the global
  floor remains `sum(REQUIRED_MODULE_MINIMUMS.values())`.
- Startup validation passed **10/10** in 0.006 seconds. The one complete
  authoritative suite discovered/executed/passed **612/612** in 764.184
  seconds with failures, errors, skips, expected failures, and unexpected
  successes all zero. It used Python 3.13.11, pinned uv 0.12.3 in offline mode,
  and an owned PostgreSQL 16.10 `procurement_test` instance with client
  loopback verified and server address `127.0.0.1`; its directory and process
  were absent after cleanup. Two preserved pre-test setup attempts executed no
  tests: one lacked an explicit Python locator and one found an offline wheel
  absent from cache. The passing run used a private copy of the already
  lock-matching environment and no network.
- Evidence is mode 0600 under
  `.ai-auth/codex/evidence/consolidated-merge-hook-wright-20260912T224620Z/packet-a/`.
  Focused/startup/full log SHA-256 values are respectively
  `6833eee6810c8dcfd3926bb11337966182ccd20c3e071cda86ed87897ba9ff8c`,
  `67aa7963919dca08a76bd01fb733289c46d8c14503a4bbe7e4fe61a7b8301025`,
  and `43a2bd858bd7d3add5475efa6f4cad4d3e084e7b728e650f3a6ec0588329d8fa`.
- A bounded read-only challenger found no P0/P1/P2 source or test defect. The
  host's ordinary ambient shell does contain credential variable names; no
  value was read or printed. Clone creation, every material writer/test/freeze
  command after that fact was surfaced, and each hook subprocess used explicit
  `env -i` or a constructed environment. This is process isolation evidence,
  not a claim that the ambient host environment is uncredentialed.
- **Concrete receiver inventory:** the local proposed repository
  neutralization is verified, and installation in the one inspected connected
  checkout is **VERIFIED OFF** because its exact files still contain the old
  registration and mutating script. Whether that checkout is the loaded source
  for either exact app, and each app's installed/platform-loaded/cached state,
  are **NOT EXPOSED**. The sole GitHub Actions workflow is **VERIFIED ON** for
  PRs to and pushes on main, while deployment/operational-database mutation
  from that workflow is **VERIFIED OFF**. GitHub webhooks/installed-app settings
  are **NOT EXPOSED**.
- Original app `Buffalo Procurement System`, replId
  `3ffc2cc4-b7c3-478b-999d-8214873cceae`, and live deployment
  `abcc03bd-9cd4-47fa-8f3e-9b198156c4f9` are **VERIFIED ON**. Its installed
  SHA/config, automatic GitHub sync, loaded/cached hook, automatic publication,
  schedules/webhooks, and hook-context `DATABASE_URL` are **NOT EXPOSED**.
  Historical authorized application paths prove operational database access
  existed, not that this hook receives it. Sibling `Buffalo Procurement System
  (1)`, replId `51491277-e96e-4466-9d9e-b9a6f23a79ea`, is a **VERIFIED ON**
  possible receiver whose current deployment is **VERIFIED OFF**; its checkout,
  sync/publication settings, cached config, and credentials are **NOT EXPOSED**.
- No screenshot bytes were present in the supplied attachment directory. The
  owner-described image is retained as testimony only: it shows the Wright
  branch/upstream, a clean status, a 19-hour-old fetch, and Sync/Pull/Push plus
  a closed settings menu. It does not identify an app/replId, exact SHA,
  current synchronization, disabled automation/hook state, or deployment
  source/revision, and it does not show PR #23 merged.
- **Safe future installation, not executed:** first obtain administrator/UI
  evidence placing both exact replIds in source-change quarantine, with
  automatic GitHub sync/import and automatic publish/deploy-on-source-change
  explicitly OFF. Without pull/merge/sync/restart/publish, inspect and preserve
  each actual checkout; install and hash-verify the inert script first through
  a non-Git path, then remove/hash/TOML-verify the installed `.replit` stanza.
  If loaded/cached hook state cannot be read back without restart, retain the
  quarantine and stop. Only then overlay the other three reviewed files. A
  later repository push requires separate authorization, review, and fresh
  exact-candidate CI; re-enabling sync, main merge, or publication remains a
  separate boundary.
- PR #23 remains on hold. This local candidate changes its reviewed tree and
  cannot reuse its current review/CI checkpoint. No remote ref, PR, CI,
  connected-app file, platform setting, deployment, operational database,
  Shopify, mapping/price, maintenance SQL, supplier, or order action changed.
  The consolidated task may proceed only to the separately isolated local
  Wright structural remediation; this candidate itself stops before delivery.

### PR #23 server-side-loopback CI remediation — TESTED / REVIEW PASS / FRESH GITHUB CI PENDING

- The owner-supplied diagnostic kit was verified before use. The outer ZIP is
  138,223 bytes with SHA-256
  `1bde7414c04244243047ecbbec74abf2d96042b7c238640c45aa335e4d31b2f8`;
  all seven payload members listed in `SHA256SUMS.json` match. Its original
  unmodified Actions-log
  archive is 120,003 bytes with SHA-256
  `e0e083a4881c0ab56192c1d7628b23eb7de676a199526b55cb2d231580d94a56`;
  the raw main log has SHA-256
  `20a1baafc9e4fb2ed819c6c96521f86b2e57a1de27e06f5f619139e5e0eb3cf2`.
  The archive remains outside Git.
- Original Actions run `34185466802`, attempt 1, job `101932809520`, checked
  out `f7bbb45a31953eccd4ec5016269057e9e2c003d3`. That merge checkout and exact PR
  source `ec71fe9c5a6f13832a8cad65b065be9747010486` share tree
  `543be91aee06386b7889a1fc4198eaafe89e74df`. The complete log proves
  **599 discovered / 599 executed / 562 passed / 11 failures / 26 errors** in
  958.285 seconds, with every other abnormal counter zero. All 37 abnormalities
  were in `MondayWorkflowPostgresTests` and repeatedly surfaced
  `CURRENT_SALES_COVERAGE_UNPROVEN`; startup passed **10/10** and the Phase 4
  corrective module's 70 entries all passed. This was not a timeout.
- Work was isolated on `codex/pr23-ci-loopback-remediation`, created at exact
  PR source `ec71fe9c`. The reviewed implementation commit is
  `07ba389fd6ea956890bcbea2e53b5bc8036a8788`, tree
  `c4e428901099d784e2fc4be446142b569e2b43db`, with that source as its sole
  parent. It changes exactly seven CI/test-harness files: the Procurement CI
  workflow, deterministic test runner, shared PostgreSQL test support, Monday
  workflow tests, two existing database-safety mock fixtures, and runner
  self-tests.
- Real disposable reproduction used the workflow's exact digest-pinned
  PostgreSQL 16.14 image. Through the old default bridge and published
  loopback client port, PostgreSQL measured `inet_client_addr=172.17.0.1` and
  `inet_server_addr=172.17.0.2`; server-side loopback was false. The full Monday
  module then reproduced the original distribution exactly: **54 executed / 17
  passed / 11 failures / 26 errors**. Four representative synthetic-path tests
  failed while the canonical-sales control passed. This is local measured
  topology evidence, not a claim that the supplied original Actions log
  recorded `inet_server_addr()`.
- With the same image on owned Linux host networking and PostgreSQL explicitly
  bound to `127.0.0.1`, both client and server addresses measured
  `127.0.0.1`. The same representative set passed **5/5**, including the
  canonical-sales control, and the complete Monday module passed **54/54**.
  The workflow now creates that loopback-only disposable topology at a generated
  port with a generated credential that is not logged and tmpfs data, validates URL,
  database name, PostgreSQL major, and server address before suite work, and
  removes only the captured owned container ID while preserving the original
  test exit status. The timeout remains 20 minutes.
- Generic test-database validation now reports
  `client_url_loopback=verified` separately from `server_address`; it does not
  reject bridged databases globally. The Monday PostgreSQL class alone opts
  into the unchanged runtime server-side-loopback contract before any fixture
  DDL. A negative real bridge check collapsed the former cascade to one
  class-level error with 51 PostgreSQL Monday tests unexecuted and the measured
  server address reported; the three pure Monday tests are outside that class.
  The runtime synthetic authority check itself is unchanged.
- Three substantive runner tests were added: generic server-address recording
  without global rejection, exact Monday acceptance of `127.0.0.1`/`::1` plus
  bridge rejection, and static workflow ownership/topology checks. No existing
  test method, skip policy, timeout, assertion, or floor was removed or
  weakened. `test_test_runner.py` rises from 21 to **24** and the sum-derived
  global floor rises from 599 to **602**; Monday remains **54**.
- Candidate validation passed: runner self-tests **24/24**; focused affected
  cases **5/5**; Monday **54/54**; pinned-uv startup hardening **10/10**; and
  one full run through the workflow's final-step topology completed in 751.199
  seconds at **602 discovered / 602 executed / 602 passed**, with failures,
  errors, skips, expected failures, and unexpected successes all zero. An
  earlier material-candidate run exposed four stale three-column database mock
  rows (**598 passed / 4 errors**); only those mock rows were extended with the
  newly queried address, their fail-before-DDL assertions then passed **4/4**,
  and only the later 602/602 run is accepted. YAML parsing, Python compilation,
  `uv 0.12.3` lock validation, `git diff --check`, added credential-marker
  review, and owned-container cleanup also passed.
- Local execution used host `uv 0.9.24` for the short workflow setup/preflight
  snippets; the authoritative suite wrapper detected that mismatch and ran the
  suite through `uvx`-provided **uv 0.12.3**, and startup/lock validation was
  separately repeated with explicit uv 0.12.3. The hosted workflow installs uv
  0.12.3 before these snippets, but only fresh Actions execution can prove that
  hosted path. Local evidence is not reported as fresh GitHub CI.
- Two independent static reviewers returned **PASS** with no P0/P1/P2 findings
  on exact implementation commit `07ba389f`. They independently confirmed the
  owned cleanup/credential boundary, targeted rather than global preflight,
  exact test floors, preserved canonical controls in the corrected topology,
  and byte-identical protected scope. Static review is not execution evidence.
- Product runtime (`procurement/src`), schema and migrations
  (`procurement/db`), canonical authority, Master Plan, `rules.toml`, supplier
  readers, `scripts/procurement-tests`, `uv.lock`, and `pyproject.toml` are
  byte-identical to `ec71fe9c`. Production database connections/writes,
  Shopify calls/writes, mapping or price approvals, persistent-foundation SQL,
  supplier actions, and PO/order actions were all **0**. No existing PR branch,
  PR metadata, Actions run, merge target, deployment, or operational state was
  changed.
- **Exact next authorization boundary:** stop at this tested remediation
  handoff. A separately authorized integration must preserve PR #23 history,
  apply the reviewed child without pushing directly to the preserved source by
  accident, and then obtain fresh exact-head GitHub CI. Until that CI is
  reviewed, this is a **TESTED CI REMEDIATION — NOT INTEGRATION OR DEPLOYMENT
  APPROVAL**. No PR change/retry, merge, deployment, production connection,
  Shopify action, supplier communication, or PO/order action is authorized.

### Overnight unblock and supplier-format regression preparation — COMPLETED / STOPPED AT HANDOFF

- The one bounded window began at `2026-09-11T03:56:29Z`, ended at
  `2026-09-11T05:19:00Z`, and had a hard deadline of
  `2026-09-11T11:56:29Z` with
  final reserve beginning `2026-09-11T10:41:29Z`. Work stopped early because
  every eligible packet was completed or reduced to an exact external
  dependency; there was no deadline overrun.
- New reviewable outputs are: the frozen maintenance-identity correction;
  an exact PR #23 failure-evidence dossier; a reproducible prospective
  integration tree and handoff-conflict proposal; an executable fabricated
  supplier-format conformance corpus with a presence-aware pure helper; and a
  provider-neutral identity/evidence/supplier-configuration preview. Private
  evidence is under
  `.ai-auth/codex/evidence/overnight-20260911T035629Z/`; it remains host-local
  and has no proven off-host backup/readback.

| Packet | Terminal status | Exact boundary |
| --- | --- | --- |
| A — maintenance identity | `DONE AS STATIC DESIGN / EXECUTABLE PROOF UNRUN` | Frozen local/origin branch `codex/persistent-mapping-foundation-design` at `b0c8d3fec8ec57e57881e91615cc6f7c3cf75b4d`, tree `251643acdf6aa68c02241d198eb5ad96edba54c4` |
| B — PR #23 CI | `BLOCKED_WITH_EXACT_DEPENDENCY` for root cause | Existing attempt-1 job log for run `34185466802`, job `101932809520`, must come from an authorized Actions reader |
| C — integration rehearsal | `DONE AS REHEARSAL / NOT_MERGED / NOT_GITHUB_CI` | Hypothetical commit `d5ee31dd0728ba98141f2083075dca92dbb1189e`, tree `c9fc8959d5864ee67331d8c972e3671f4a92f8fd`; reconstructable from a verified small bundle |
| D — source-format regressions | `DONE AS SYNTHETIC QA PREPARATION` | Code candidate `ff58fdfe6a66864c088eac8d13b97f2686ec92e2`, tree `21658016a03d03c706a43824ea4aa69a42817711`, exact parent `a056e111...` |
| E — prerequisite previews | `DONE AS DRAFT / UNPUBLISHED / FAIL-CLOSED` | No provider, account, policy, role, schedule, or operational authority selected |

- **Packet A:** the two-document-only delta is frozen and pushed. Its proposed
  release config now pins an exact independently approved ordered
  `(session_user,current_user)` pair set; missing/mismatched configuration,
  caller substitution, forged arguments/GUCs, arbitrary role recombination,
  application invocation, and forbidden direct/transitive role topology fail
  closed at the mapping-family boundary. Planned row 26 includes those cases
  without changing the still-unexecuted **39 PostgreSQL + 3 pure/static**
  matrix. Proposed-Python AST, fixed-vector hashes, counts, formatting, and
  bounded secret checks passed. Read-only helper review of exact remediation
  `f5791627...` returned `PASS`; that is not represented as Claude's requested
  independent confirmation, which remains pending on frozen `b0c8d3f...`.
  No proposed persistent SQL or planned acceptance test was executed.
- **Packet B:** current remote identities remain `origin/main=f308ac666...`,
  PR source `ec71fe9c...`, and pull merge `f7bbb45a...`; source and pull merge
  share tree `543be91a...`. Lock validation, locked installation, and startup
  passed remotely. The suite step ended with exit `1` after 959 seconds—241
  seconds before the workflow timeout—with one generic annotation, no artifact,
  and no accessible traceback or final runner summary. Existing exact-tree
  local evidence remains `599/599` in 787.161 seconds, but it is not GitHub CI.
  Timeout and pre-suite bootstrap failure are contradicted; the precise
  assertion/environment/fixture/resource cause is unknowable without the
  existing job log. No behavioral patch or rerun is justified.
- **Packet C:** scratch Git preserved ancestry by merging exact PR source
  `ec71fe9c...` then frozen design/reader lineage `b0c8d3f...`, with merge base
  `88bf800...`. Git reported exactly one conflict,
  `docs/CODEX_HANDOFF.md`; the proposed resolution retains both histories and
  changes no runtime, SQL, configuration, security, test, or runner semantics.
  Migrations remain exactly schema plus `001`–`013`; no persistent-mapping
  migration exists. Discovery is `689/689`, supplier-review focus passed
  `90/90` in 2.312 seconds, and startup passed `10/10`. The single permitted
  full suite was externally interrupted after clean observed results but before
  any final count/exit; it is **not a pass**, and no second suite was run. The
  3,539-byte prerequisite bundle SHA-256 is
  `2716f895cae61caa059d7271c630ee6077914952ff7b0904c9f1fa59546107b1`;
  `git bundle verify` passed.
- **Packet D:** the isolated QA commit changes exactly the fabricated eight-line
  JSONL corpus, a private-input-free pure test helper, a nine-method test module,
  and the exact runner floor `9`; no `procurement/src`, migration, config,
  lockfile, workflow, or production extractor changed. Cases retain literal
  codes/suffixes/scope, occurrence versus offer identity, units/tiers,
  continuation boundaries, threshold versus price changes, literal report
  periods, the existing valid 27-field price contract, absent/null/zero,
  arithmetic contradictions, mutually exclusive split-fee accounting,
  regular/gift/special/combo separation, deal/base separation, rejection, and
  clarification memory. Every public row is fabricated and declares zero
  mapping, selection, price, Shopify, supplier-contact, and order effects.
  Reviewer-discovered SF-05 contract invalidity and SF-06 fee double-counting
  were corrected; bounded final review returned `PASS` with no P0/P1/P2.
  Focused tests passed `9/9`, startup `10/10`, and the authoritative safe
  wrapper passed **686 discovered / 686 executed / 686 passes** in 663.595
  seconds with every abnormal counter zero on Python 3.13.11/PostgreSQL 16.9.
  The extractor remains `NOT_IMPLEMENTED_NOT_TESTED`, and a genuine later
  edition remains `NOT_PROVEN`.
- **Packet E:** the draft recommends provider-neutral OIDC Authorization Code
  with PKCE S256 at FastAPI, opaque issuer-scoped principals, deny-by-default
  server-owned action/object capabilities, and separate application,
  maintenance, policy-service, and Shopify credential identities. Official
  OIDC/OAuth and current Replit access documentation were checked. The
  least-privilege matrix separately covers cost view, evidence download,
  intake, mapping, routine selection, price approval, cost/retail/SKU sync,
  reversal, order approval, and order release; no wildcard admin bypass is
  proposed. The exact three draft linkage classes are independent raw/catalog
  GTIN, exact current Shopify SKU plus distributor-product identity, and prior
  human-approved external-crosswalk fingerprint. They remain unpublished and
  policy approval therefore fails closed.
- Supplier configuration remains a preview only. Available evidence shows one
  September-labeled source set, not recurrence or complete validity. Empire and
  Southern base/change reports remain separate; Latitude, Monsieur Touton,
  NY Wine & Spirits, Try-It, Winebow, and Wright each remain one-observation
  evidence; genuine Skurnik is absent. Try-It's historical delivery statement
  is not price cadence. Templeton remains exactly two item-scoped `NOT FOUND`
  records with no mapping, price, order, vendor-wide, or historical-sales
  authority.
- Four pending inputs remain tied narrowly: private IdP/account-role assignment
  blocks private route exposure and real human actions; owner publication of
  the three evidence classes blocks only policy-approved mapping; unattended
  SKU authority blocks only a later unattended executor; supplier cadence,
  validity, and scope blocks price scheduling/carry-forward/overlays. Separately,
  an approved maintenance-pair configuration blocks real migration
  publication/application/replay, not static design or disposable testing.
- Ten original supplier PDFs and their hashes are locally present. Original S1
  archive SHA-256 `461eda8e...38ff`, clarification/profile A1 archive SHA-256
  `ac4f02d1...0293`, genuine Skurnik, and a genuine later edition remain
  missing or `NOT_PROVEN_LOCAL`; no V5 artifact is substituted. The precise
  future transfer is the original bytes followed by hash verification.
- `procurement/docs/PHASE_STATUS.md` is unchanged because no program phase or
  release milestone changed. Persistent-foundation implementation/SQL,
  operational DB and Shopify access, roles/permissions, approvals, activation,
  supplier contact, orders, deployment, main/PR mutation, merge, and CI retry
  were all zero/not performed.
- **Single highest-priority next authorization:** authorize a repository
  administrator or Actions reader to transfer the existing PR #23 attempt-1
  job log byte-for-byte with a retained hash. Diagnose its first traceback and
  final runner/service evidence before authorizing any CI rerun, behavioral
  patch, foundation integration, or dependent persistent-mapping implementation.
### Overnight Packet A maintenance-identity correction — COMPLETE AS DESIGN / STATIC REVIEW PASS / FROZEN AT CLOSEOUT

- The expanded overnight window began at `2026-09-11T03:56:29Z`; its hard
  eight-hour deadline is `2026-09-11T11:56:29Z`, with the final 75 minutes
  reserved from `2026-09-11T10:41:29Z`. The design branch was reverified clean
  and synchronized at exact parent
  `faad4bb2c327485c5409be89a8c592cb8201efd3`, tree
  `5defb293425e05bc82acbf38b88e561d569abbf0`, before the correction. No
  unexpected work was discarded.
- The maintenance-identity specification commits are initial correction
  `b49850b3a28f6810f19d333e9967039bd29443ed` followed by review remediation
  `f5791627feedfefe2becddffebc70e2a25ffa719`. The resulting tree is
  `af31285d372ad50c88dbb3d1d03b30831be14b3c` and the specification blob is
  `31ae73d0940de7caca7f60cf204db161bfe22f58`. Those commits change only
  `docs/superpowers/specs/2026-09-10-persistent-mapping-foundation-implementation-spec.md`.
  This closeout changes only `docs/CODEX_HANDOFF.md`; the final Packet A delta
  from `faad4bb...` is therefore exactly the two authorized documents. Once
  this closeout is committed and pushed, that branch tip is the frozen NEW-1
  confirmation target and later packets must not move it.
- **NEW-1 implicit caller trust — corrected in design, unexecuted.** The
  proposed release manifest now pins a server-owned maintenance-identity
  configuration reference, its full-document SHA-256, and the SHA-256 of its
  canonical non-empty ordered exact `(session_user,current_user)` pair set.
  The configuration is a separately approved release/deployment input. Actual
  production role names remain unassigned; missing, placeholder, malformed,
  wrong-release/schema, empty, or hash-mismatched input refuses and the caller
  is never substituted as a default.
- The config shape is now mechanical rather than implied: one exact-key JSON
  object with an exact array of
  `{session_user,current_user}` objects, sorted exact role names, specified
  UTF-8 canonical separators/key ordering, and one final LF for the full file.
  A fabricated test vector fixes independently reproducible config and pair
  hashes. Publication must prove the parsed config, manifest fields, and exact
  rendered SQL literals agree before migration/function hashes are accepted;
  tuple-shaped or merely self-consistent wrong literals refuse.
- The proposed runner loads only that literal manifest reference and verifies
  PostgreSQL's complete observed pair before either role is exempted or any
  persistent-mapping-family SQL runs. An unapproved application invocation or
  application-origin `SET ROLE` stops at that boundary. The same check runs
  before proposed authority DDL and again before signature publication. The
  accepted scope remains narrow: schema-through-013 legacy files may already
  have committed before this mapping-family refusal; no mapping marker,
  authority row, or role membership may change.
- The proposed installed topology helper embeds the same canonical pair
  contract/config digest as reviewed SQL literals, recomputes the pair digest,
  and reads PostgreSQL's own `session_user` and `current_user`. Its complete
  source/properties remain independently hash-pinned by the runner. The
  no-argument installed assertion invokes it as its first trust-boundary
  operation. A caller argument, request actor, mutable `meta` row, custom GUC,
  direct health-check call, or arbitrary combination of individually known
  roles cannot alter the expected pair.
- Maintenance-pair rotation is explicitly staged. Adjacent releases require a
  non-empty old/new pair intersection and the invoker must be in it. Replacing
  disjoint sets requires one release that adds a new pair while retaining an
  old transition pair, then a second release that removes the old pair. A
  one-step disjoint change refuses; no caller or administrator is silently
  grandfathered as a bridge.
- Real maintenance continues to scan every other non-superuser login's
  direct/transitive `SET ROLE`, `INHERIT`, mixed owner paths, and effective
  schema/relation/column/function privileges. No `SECURITY DEFINER`, grant,
  membership change, application permission, startup credential, or actual
  identity configuration is proposed. Superusers remain trusted database
  administrators outside the ordinary ACL threat model; this check is not
  claimed to defeat a malicious administrator. Ordinary application startup
  cannot implicitly act as maintenance. A later approved integration must bind
  and invoke the separate approved maintenance session or the mapping migration
  remains blocked.
- Planned PostgreSQL row 26 now covers an approved exact pair, application
  runner and direct-assertion calls, application-origin role assumption,
  direct/transitive owner paths, missing/mismatched binding, recombined roles,
  and forged arguments/GUCs, including zero mapping marker/authority/member
  effects. It remains one method, so the unexecuted matrix stays exactly **39
  PostgreSQL + 3 pure/static methods**, 42 unique names, with planned floors
  39 and 3 and a sum-derived global floor.
- Static writer checks passed: the one proposed-Python block parses with
  `ast` (529 lines); both fixed vector hashes reproduce; the matrix is exactly
  39+3 with 42 unique test names; the
  proposed SQL still contains exactly five tables, four views, and 35 functions
  with 35 pinned search paths; dollar tags balance; `git diff --check` and the
  bounded added-line secret-pattern scan pass. The proposed SQL was not parsed
  by PostgreSQL, executed, or accepted against a database. No full suite was
  run for this documentation-only delta.
- Runtime and operational authority remain byte-identical to the parent:
  `procurement/src=01b78c126549a576d3e182925a976e239a3ac84b`,
  `procurement/db=5033259c8a99d49a5900dc2db224dbf30484cf1e`,
  `procurement/config=ecc9a177de316fa987f51c3079b8a8da25e3650e`,
  `procurement/tests=93d1701d6e232802d45241911f74aa2bc6c53ef5`, and
  `procurement/tools=a66ee05ca5ae08a18a8707afba82b807e7046a49`.
  Canonical authority, CURRENT, Master Plan, rules, and phase-status bytes are
  also unchanged. SQL/migration execution, operational DB access, Shopify,
  role/permission changes, approvals, activation, PR/CI mutation, integration,
  deployment, supplier contact, and orders remain zero/not performed.
- Narrow reviewer `/root/packet_a_static_review` initially returned **REQUEST
  CHANGES** on
  `b49850b...`: runner tuples and SQL objects lacked one normative
  serialization, and a disjoint pair rotation had no possible one-release
  invoker. Both findings are corrected in `f579162...`; bounded static recheck
  returned **PASS** on exact `f579162...` and combined `faad4bb..f579162`
  with no remaining P0/P1/P2. The reviewer independently reproduced both
  fixed hashes, parsed the 529-line Python block, and confirmed 39+3. This is
  static design approval only, not SQL parsing/execution, PostgreSQL acceptance,
  integration approval, or deployment approval.
- Short independent-confirmation prompt: review only the final two-document
  delta from `faad4bb...` on
  `codex/persistent-mapping-foundation-design`; verify exact independently
  configured session/effective-role pair binding in runner and direct assertion,
  row 26, unchanged 39+3 count, and zero caller/GUC/meta default; treat all SQL
  and tests as unexecuted and do not reopen Claude's seven closed findings.

Overnight continuation ledger at this checkpoint:

| Packet | Status | Durable boundary |
|---|---|---|
| A — maintenance identity | `DONE AS STATIC DESIGN / EXECUTABLE PROOF UNRUN` | Frozen at this closeout; do not move the branch afterward |
| B — PR #23 CI | `DIAGNOSTIC DOSSIER COMPLETE / ROOT CAUSE BLOCKED` | Existing attempt-1 log from an authorized Actions reader is the exact missing evidence; no rerun or patch is justified yet |
| C — integration rehearsal | `NOT STARTED` | Private scratch only after A freezes |
| D — source-format regressions | `READ-ONLY INVENTORY COMPLETE / QA WRITES NOT STARTED` | Isolated `codex/supplier-format-regression-prep` must start from exact `a056e111...` |
| E — prerequisite previews | `NOT STARTED` | Static/current-source recommendations and private inventory only |

### Persistent mapping construction remediation — COMPLETE AS DESIGN / IMPLEMENTATION STILL UNAUTHORIZED / STOPPED

- The owner accepted Claude's independent **REQUEST CHANGES** verdict on the
  initial construction specification and authorized one documentation-only
  remediation. Work began from a clean, synchronized local/upstream/live
  `codex/persistent-mapping-foundation-design` at exact
  `13bbb48d4b3f1d529f9b794e11188d53ad11155c`, tree
  `1d01359456c70a57be133b73f66f11c6b54198f1`. That checkpoint remains the
  direct ancestor; no amend, reset, rebase, force-push, merge, cherry-pick, PR,
  or CI action was performed.
- The identifiable specification-remediation commit is
  `69a99a74106dad6da3637e623e2e81eb9e4672bd`, tree
  `c1bab73a2c6a7053ed3e3b7f98b3a60620d3888d`, with specification blob
  `fd0ec4b92f039964fe19115dbb65722a3b05136e`. It changes only
  `docs/superpowers/specs/2026-09-10-persistent-mapping-foundation-implementation-spec.md`.
  The closeout commit containing this entry adds only `docs/CODEX_HANDOFF.md`;
  therefore final scope from `13bbb48...` is exactly those two authorized
  documents.
- **P1 independent replay trust anchors — design-remediated, unexecuted.** An
  ordered literal runner manifest binds each reviewed release, migration bytes,
  PostgreSQL major, stable schema name, both validator/calculator definitions
  and properties, and every non-catalog helper. Runtime schema OIDs bind catalog
  reads during one invocation but are not portable hash inputs. Trusted catalog
  inspection precedes either anchor invocation; database metadata cannot choose
  an older version. Exact manifest prefixes permit a reviewed v2 transition
  without v1 SQL overwriting it, while missing/unknown/coordinated tampering
  refuses.
- **P1 explicit schema and safe resolution — design-remediated, unexecuted.**
  The proposal binds one explicit non-system/non-temporary target schema by
  safely quoted name and invocation OID, qualifies authority/marker/anchor
  references, and gives every owned function a signed path with explicit
  `pg_temp` last. Legacy unqualified DDL uses a separate target-first path.
  Only `schema_postgres.sql` may install genuinely absent pgcrypto; installation
  and post-verification share its transaction. Preinstalled and fresh paths
  refuse target/helper decoys, wrong extension membership, untrusted effective
  `CREATE`, unusable targets, wrong controlled resolution, or a non-16 server
  before a marker commits.
- **P1 effective ownership and role membership — design-remediated,
  unexecuted.** The generic boundary treats the explicitly invoked maintenance
  principal and superusers as trusted administration and every other
  non-superuser LOGIN as untrusted. Direct/transitive `SET ROLE`, `INHERIT`, and
  mixed paths plus effective schema/relation/column/function privileges are
  checked. Unsafe topology refuses and is reported; the migration neither
  invents production role names nor changes memberships. Custom
  `procurement.*` settings alone are never identity.
- **P1 DEFER without invented identity — design-remediated, unexecuted.**
  Candidate operational keys are conditionally nullable. DEFER preserves the
  immutable batch/candidate, actual ABSENT/EXPLICIT_NULL/VALUE evidence, reason,
  and verified human provenance while storing null operational targets, keys,
  package, mutable fingerprints, and results. APPROVE remains fully strict;
  REJECT requires the separately defined exact Variant/vendor/supplier scope.
  DEFER has no offer, rejection, approval, selection, price, Shopify, or order
  effect.
- **P1 concurrent idempotency and offer reuse — design-remediated,
  unexecuted.** Intake, mapping, and selection authenticate before replay
  disclosure, acquire a payload-neutral operation/scope/key session lock on a
  dedicated backend before a fresh `SERIALIZABLE` snapshot, recheck the complete
  request, and use deterministic business-lock order. Known-abort automatic
  retries are limited to proven `40001` or `40P01` cases. Separately, an unknown
  COMMIT outcome may start a new attempt only after a new authenticated,
  idempotency-locked lookup proves the original backend gone and key absent;
  otherwise it returns `COMMIT_OUTCOME_UNKNOWN`. Both paths share three total
  attempts, a five-second lock wait, and a 30-second operation limit, with
  explicit cleanup. The service locks the operational offer key
  before lookup/create; a changed create-to-link result requires a fresh preview,
  new confirmation, and new key. Every historical approval permanently binds
  key to offer even when effectiveness later changes.
- **P2 test registration — corrected in design, unexecuted.** There is no
  proposed `TEST_MODULES`. The expanded matrix contains exactly **39 planned
  disposable-PostgreSQL methods plus three planned pure/static methods**, 42
  unique names. Planned floors are
  `test_persistent_mapping_foundation_postgres.py: 39` and
  `test_persistent_mapping_foundation_contract.py: 3` through
  `REQUIRED_MODULE_MINIMUMS`; discovery remains `test_*.py` and the global
  floor remains sum-derived.
- **P2 migration-lock scope — corrected in design, unexecuted.** Runner and SQL
  use one version-independent, schema-scoped mapping-family transaction-lock
  key. The claim begins only at the mapping family: concurrent invocations may
  already have re-executed and committed legacy schema-through-013 files. It is
  not whole-run serialization or whole-chain rollback.
- The matrix retains every prior acceptance requirement and adds substantive
  trust-anchor, hostile-schema/helper, recursive-role, unresolved-DEFER,
  concurrent intake/mapping/selection, confirmation-sensitive offer reuse,
  inverse different-key/same-offer concurrency, retry exhaustion, lock cleanup,
  and unknown-COMMIT cases without changing the five-table/four-view slice.
  Fresh validation uses the actual chain; upgrade validation uses an exact 013
  predecessor that does not already contain the proposed objects.
- Static writer checks passed: `git diff --check`; one proposed-Python block
  parsed by `ast` (423 lines); exact matrix accounting `39 + 3` with 42 unique
  test IDs; proposed SQL structural accounting of five tables, four views, and
  35 functions with 35 pinned search paths; balanced dollar tags; exact
  one-file pre-closeout scope; and bounded added-line secret-pattern scanning.
  The proposed SQL was not parsed by a PostgreSQL parser, applied, or executed.
  No full suite was run for documentation-only changes.
- Read-only reviewer `/root/service_acceptance_audit` returned **PASS** with no
  P0/P1/P2 on exact spec blob `fd0ec4b...` for action-specific provenance,
  DEFER/REJECT semantics, permanent identity versus effective authority,
  idempotency/reconfirmation, inverse-key concurrency, and the 39+3 matrix.
  Read-only reviewer `/root/sql_runner_audit` returned **PASS** with no P0/P1/P2
  on that same blob for anchor ordering, fresh/preinstalled pgcrypto, controlled
  legacy resolution, stable manifest hashes, OID/temp binding, PostgreSQL-major
  validation, and the shared schema-scoped lock. Both reviews were static; no
  SQL, migration, database test, private evidence, or Shopify action was run.
  These are Codex's bounded remediation checks, not Claude's required final
  independent re-review.
- The proposed canonical, Master Plan, and `rules.toml` amendments remain text
  inside the specification only. All operational capability flags remain
  proposed false. Exact object proof from `13bbb48...` to the specification
  commit keeps `procurement/src` at `01b78c126549a576d3e182925a976e239a3ac84b`,
  `procurement/db` at `5033259c8a99d49a5900dc2db224dbf30484cf1e`,
  `procurement/config` at `ecc9a177de316fa987f51c3079b8a8da25e3650e`,
  `procurement/tests` at `93d1701d6e232802d45241911f74aa2bc6c53ef5`,
  and `procurement/tools` at `a66ee05ca5ae08a18a8707afba82b807e7046a49`.
  Canonical spec, CURRENT, Master Plan, rules, and phase-status blobs are also
  byte-identical. No migration number or executable byte was added.
- Dependency and integration status is unchanged: first establish an approved,
  green Monday foundation on then-current main; then integrate and validate the
  offline bridge, V5 reader, A1 adapter, and policy/follow-up/test closure in
  their reviewed order; then layer this design history. Only after that exact
  integrated predecessor is reverified may a newly authorized implementation
  branch assign the next migration number. This branch is neither a standalone
  main-ready patch nor integration/deployment approval.
- The four pending inputs retain narrow blockers: private IdP/named-role
  assignments block private route exposure and real human writes;
  owner-published independent-linkage evidence classes block policy approval;
  unattended SKU policy blocks only a later unattended Shopify executor; and
  supplier/book cadence-validity-scope blocks later carry-forward, replacement,
  and deal-overlay pricing. None blocks this schema design or future labeled
  disposable tests. The six answered owner questions and Shopify cost
  destination were not reopened.
- **Exact next permissible step:** Claude independently re-reviews only these
  seven remediations and their interactions against `69a99a7...`. If that
  review accepts the design and the dependency sequence later yields an
  approved integrated target, request a new authorization limited to the
  proposed canonical/config amendments, checksum-pinned runner boundary, exact
  next-numbered migration, internal no-public-route services, and registered
  39+3 acceptance tests. Independent backend/data review and owner acceptance
  remain required afterward. No implementation, SQL/migration execution,
  operational DB/private access, role change, Shopify action, real approval,
  activation, PR/CI mutation, integration, deployment, supplier contact, or
  order action is authorized now.

### Initial persistent mapping construction package — SUPERSEDED BY ACCEPTED REQUEST CHANGES

The section below is retained as historical evidence for the initial package
at `0bfcf48...` / `13bbb48...`. Claude's later REQUEST CHANGES verdict supersedes
its construction-ready status; the remediation section above is the current
state and still awaits Claude's bounded independent re-review.

- This documentation task began from a clean, synchronized preserved branch
  `codex/supplier-mapping-review-policy-followup` at exact
  `a056e111e2f21b96a9452be9a559e10f03805a6f`, tree
  `22552b1460a360823b3f35558a995855af887596`. Local branch, upstream, and the
  live remote ref were identical before isolation and remained identical at
  closeout. Work is isolated on
  `codex/persistent-mapping-foundation-design`; the independently reviewed
  construction-specification commit is
  `0bfcf48fbc3372b4975437536b8ab907bf11ec19`, tree
  `a20744383869050d09bdfefb8d33e7ea52e2d403`, with specification blob
  `d677e87d93420ea4b2e81f976260dec4121baa31`. The closeout commit containing
  this entry adds only the handoff to that design-only history.
- The package is
  `docs/superpowers/specs/2026-09-10-persistent-mapping-foundation-implementation-spec.md`.
  It preserves, rather than replaces, reviewed design blob
  `362d37e9300a5ba7007bf5ca7308e09ad03d411d`. Its proposed SQL remains outside
  `procurement/db`; no migration number, runtime/config toggle, authority byte,
  schema object, role, route, or persistent record was created by this branch.
- Read-only ref inspection found live `origin/main` at exact
  `f308ac666a2377f540e528bc873463daecc20cf8`, tree
  `0a8a2ea80721a97858c2120545d1e6b6f3805247`. The local branch named `main` is
  divergent at `4bde08152cf958dc97686e01a4f27d83fdb4961f`, two local-only / 52
  origin-only commits, and is not an integration target. The source lineage is
  39 commits unique from merge base `1920a16a6dc13a1b4357315f5049b938cbe7c0e2`;
  this package is not a standalone cherry-pick onto current main.
- PR #23 remains an open draft whose current integration candidate is
  `ec71fe9c5a6f13832a8cad65b065be9747010486`, tree
  `543be91aee06386b7889a1fc4198eaafe89e74df`. Public metadata reports 14
  commits, 65 files, `+20,781/-146`, `mergeable=true`, `rebaseable=false`, and
  `mergeable_state=unstable`; its body is stale. Recorded CI run `34185466802`
  passed startup but its full-suite job exited 1 after 959 seconds. The public
  response does not expose the cause, authenticated `gh` metadata is
  unavailable, and detailed logs were previously HTTP 403/admin-only; those
  known failed access attempts were not repeated. Read-only merge-tree analysis
  predicts a `docs/CODEX_HANDOFF.md` conflict; it is not per-commit or behavioral
  compatibility proof.
- **Recommended future integration order:** first turn the Monday foundation
  into an approved, exact, green integrated baseline on then-current main;
  next integrate and independently validate the offline bridge
  `fa594b6..2a7192f`, V5 reader `48f5b35..6528bc6`, A1 adapter
  `7e57301..9ef51a2`, then policy/follow-up/test closure
  `db39429..a056e11`; next layer this design package; only then create a newly
  authorized implementation branch. Preserve reviewed boundaries, resolve the
  handoff deliberately, and re-prove floors/full CI on the integrated bytes.
  No part of this sequence was executed here.
- The intended migration predecessor is the exact integrated
  `013_monday_p1_remediation.sql` chain, including
  `monday_price_book_contract='v2-future-only'` and
  `monday_p1_remediation_contract='v1'`, only if no intervening migration lands.
  The future implementer must recheck that chain and assign the next number;
  this package deliberately uses
  `PROPOSED_UNNUMBERED_persistent_mapping_foundation.sql`.
- The proposed first slice contains five authority tables: immutable review
  batches, immutable review candidates, append-only mapping decisions,
  append-only routine-selection events, and narrow current-selection heads. It
  provides effective-decision, diagnostics, selected-offer, and shadow views,
  exact keys/constraints/indexes/functions/triggers, no backfill, and one
  transaction per migration or application operation. It reuses the existing
  Variant, vendor, supplier-offer, rejection, price, artifact, and recommendation
  contracts; it creates no parallel catalog or price engine.
- Printed occurrences, operational offers, mapping decisions, and routine
  selections remain separate. Repeated occurrences/tiers can share one exact
  operational offer; material package/conversion/qualifier/component differences
  cannot collapse; supplier-code reuse cannot rewrite an old identity. Existing
  active vendor/code uniqueness and referenced/priced offer protections remain
  mandatory. A mapping approval may create an inactive, unpriced offer, while a
  second confirmation may select only an independently eligible mapped regular
  offer. Neither action activates the offer, creates price, changes legacy
  recommendations, or authorizes Shopify/procurement effects.
- Publication of the migration additionally requires the specified narrow
  `apply_schema.py` change: numbered persistent-mapping migrations carry exact
  content-addressed headers, store their raw-file SHA-256, acquire a transaction
  advisory family lock before reading the marker, and on exact replay validate
  the current contract then skip historical SQL. Legacy/mismatched checksum
  markers, missing contract/signature metadata, concurrent different-byte first
  apply, or catalog drift fail closed. This prevents an old `v1` file from
  overwriting a later checksum-pinned contract transition.
- The migration proposal pins the exact predecessor index predicates, trigger
  functions/bytes/events and nine-column `UPDATE OF` attachment, and required
  eligibility function. Its installed logical catalog signature covers new
  columns/types/defaults/**column ACLs**, constraints, indexes, triggers,
  functions, views, owners, and relation/function ACLs. It revokes `PUBLIC`,
  inherited named-role, and per-column privileges before signing; no application
  role is invented or granted.
- Service boundaries are internal only and require explicit `SERIALIZABLE`
  transactions, a server-loaded true capability flag, a transaction-local
  capability reference, and a verified principal/role/authentication-context
  tuple. Mapping and selection use separate database-derived previews,
  confirmations, idempotency keys, and append-only records even when performed
  by the same owner. A shared token, client actor string, or custom GUC alone is
  not identity. The policy function returns false until an actual immutable
  owner-published policy and independently corroborated evidence classes exist.
- Exact proposed authority text is mirrored for the canonical system spec and
  Master Plan; the proposed `rules.toml` section leaves intake, human mapping,
  policy mapping, selection, shadow reads, activation, and recommendation
  cutover false. Those are proposals for the next authorized implementation,
  not edits made now. `CURRENT_AUTHORITY.md` and `PHASE_STATUS.md` remain
  unchanged.
- The acceptance matrix names exactly **31 disposable-PostgreSQL tests and
  three pure/static tests**, with planned module floors 31 and 3 and the global
  floor remaining sum-derived. It covers fresh true-chain and exact historical
  upgrade paths, immutable checksum replay and concurrent first apply,
  idempotency/payload conflicts, evidence/null/occurrence/offer separation,
  stale and concurrent decisions, rollback, rejection memory, V5 non-adoption,
  unchanged legacy recommendations, and zero Shopify/price/order/supplier
  effects. These are executable future criteria, **not executed results**.
  Every named principal/package and future disposable-PostgreSQL result remains
  a labeled simulation unless separately authorized evidence is actually run.
- Read-only dependency auditor `/root/dependency_git_audit` established the
  refs, provenance, PR/CI gaps, conflict risk, and integration sequence without
  a repository or external-state mutation. Bounded static reviewer
  `/root/closure_scope_audit` found and drove closure of fail-closed contract
  gaps involving rejection scoping/immutability, combo reachability, operational
  offer identity, confirmation/capability enforcement, predecessor signatures,
  version-aware replay, transaction isolation, metadata deletion, concurrent
  first apply, and relation/function/column ACLs. It returned **PASS** on exact
  `0bfcf48...` with no remaining P0/P1/P2 finding. Neither reviewer executed the
  SQL, tests, operational DB, private package, or Shopify. The scope reviewer
  made no network call; the dependency auditor's bounded external reads were
  one live-ref check and public PR metadata, with no authenticated/private
  diagnostic retry or external-state mutation.
- Documentation validation only: diff checking, balanced SQL/Python fences,
  Python AST parsing of the proposed runner fragment, acceptance-row/floor
  accounting (`31 + 3`), changed-file scope, and secret-pattern scanning passed.
  No full suite was spent on documentation-only changes. The proposed SQL was
  not applied or represented as parsed/executed acceptance evidence.
- Base-to-reviewed-candidate object proof keeps `procurement/src` at tree
  `01b78c126549a576d3e182925a976e239a3ac84b`, `procurement/db` at
  `5033259c8a99d49a5900dc2db224dbf30484cf1e`, `procurement/config` at
  `ecc9a177de316fa987f51c3079b8a8da25e3650e`, `procurement/tests` at
  `93d1701d6e232802d45241911f74aa2bc6c53ef5`, and `procurement/tools` at
  `a66ee05ca5ae08a18a8707afba82b807e7046a49`. The canonical spec, CURRENT,
  Master Plan, rules, and phase-status blobs also remain exact. Final branch
  scope versus `a056e11` is only the new construction specification plus this
  handoff.
- Four inputs remain unresolved only where they matter: private IdP/named roles
  block private route exposure and real human writes; owner-published
  independent-linkage evidence classes block policy approval; unattended SKU
  policy blocks only a later unattended Shopify executor; supplier/book
  cadence-validity-scope blocks later price carry-forward/replacement/deal
  overlays. None blocks the schema, pure tests, or labeled disposable-PostgreSQL
  construction. The six owner questions and Shopify cost destination remain
  answered and were not re-asked.
- Operational DB/private-package access, SQL/migration execution, runtime
  implementation, real mapping/selection/price records, permission changes,
  Shopify access, supplier contact, orders/POs, activation, deployment, PR
  creation/change/retry, CI retry, merge/rebase/cherry-pick, and integration
  actions in this task: `0`. **Exact next authorization boundary:** after the
  dependency sequence produces an approved integrated target, authorize only
  the first-slice canonical/config amendments, checksum-pinned runner boundary,
  exact next-numbered migration, internal no-public-route domain services, and
  the 31+3 registered acceptance tests; then require independent backend/data
  review and stop for owner acceptance. All later identity configuration,
  policy execution, pricing, activation, cutover, Shopify, and purchasing work
  remains separately scoped.

### NEW-1 / NEW-2 / NEW-3 test-only closure — COMPLETE / STOPPED AT HANDOFF

- The owner accepted Claude's narrow follow-up disposition as **APPROVE WITH
  NONBLOCKING FINDINGS**. All seven earlier findings, `LOW-1` through `LOW-5`
  and `INFO-2` / `INFO-3`, are closed and remain closed. Claude's separately
  attributed pre-correction evidence is focused `89/89`, startup `10/10`, and
  synthetic Chromium `20/20`. Claude's full-suite result is 676 executed / 673
  passes / three failures, with all three failures reproduced as unchanged-base
  environmental bootstrap failures; that run is not described as green.
  Claude private replay: **NOT RUN**. Claude private-manifest verification:
  **NOT RUN**.
- This bounded correction began from exact synchronized branch
  `codex/supplier-mapping-review-policy-followup` at
  `6838ab3485c42c2b8b764a5d7aefe45a982f3106`, tree
  `b6aa5fd37ca48f66c077fb1c449e4683c28c44c1`. The additive implementation
  commit is `438e416bc5ebec4ffc95cc1cef81669c41d64bef`, tree
  `15e361dec3abbb73d8fc3a753f3e1333863c1806`, with the starting checkpoint as
  its sole parent. It changes exactly `procurement/tools/run_tests.py`,
  `procurement/tests/test_supplier_review_real_v5.py`, and
  `procurement/tools/audit_supplier_review_browser.py`. The documentation-only
  closeout is the commit containing this entry.
- **NEW-1 CLOSED:** the final A1 module population is 29, consisting of the 28
  reviewed starting tests plus the NEW-3 regression, and its registered floor
  is exactly `29`. `GLOBAL_MINIMUM_TESTS` remains the sum of all 37 unchanged
  module registrations and is exactly `677`; no global literal was introduced.
  An in-memory scratch probe used the existing discovery/count/minimum
  machinery and removed only the three tests added by `ea9c508...`:
  `test_deeper_control_totals_require_expected_counts_and_distributions`,
  `test_a1_required_ledger_tables_fail_closed_on_name_count_and_digest`, and
  `test_pdf_page_bounds_are_labelled_as_pinned_not_independently_parsed`. The
  synthetic population became A1 `26/29` and global `674/677` and produced both
  expected minimum errors. No real test was deleted or weakened, and
  `test_test_runner.py` remains unchanged at `21/21`.
- **NEW-2 CLOSED:** the synthetic, host-resolution-blocked Chromium audit keeps
  the complete 250-result traversal as `100 + 100 + 50`, all 250 unique IDs,
  page boundaries, Previous navigation, hostile-link filtering, escaping, and
  zero external-request/runtime/console checks. It additionally proves an exact
  zero-result render, honest `0 matching Variants; showing 0; page 0/0` text,
  both controls disabled, recovery to the unique final result on page `1/1`,
  and return to the broad query on the first 100 results at page `1/3` with
  correctly reset controls. The actual final audit is `26/26`; the production
  renderer was not changed.
- **NEW-3 CLOSED:** a dedicated regression first passes a valid 20-row
  `owner_decisions` control, then changes only `PackageTable.name` to the
  namespace-prefixed `daytime_addendum__owner_decisions`. The package retains
  the original `owner_decisions` lookup key, materialized state, rows, declared
  count, raw/canonical digests, and every other dataclass field. The exact
  name/identity guard refuses it with `required A1 ledger table count or
  identity differs: owner_decisions`; no missing, streamed, short, or
  wrong-digest condition can satisfy the regression.
- Writer validation is separately attributed: supplier-review focus `90/90` in
  1.595 seconds; runner self-tests `21/21` in 0.259 seconds; Chromium
  `26/26`; startup hardening `10/10` in 0.003 seconds; and the authoritative
  safe harness `677/677` in 675.504 seconds. The full harness independently
  verified Python 3.13.11, PostgreSQL 16.9, loopback, and exact disposable
  database `procurement_test`. Discovery, execution, passes, and the derived
  global floor are all 677; failures, errors, skips, expected failures, and
  unexpected successes are all zero. Pinned `uv 0.12.3` lock checking, AST
  parsing of 99 tracked Python files, diff checking, and added-line secret
  scanning passed.
- Independent read-only reviewers `/root/closure_code_review` and
  `/root/closure_scope_audit` reviewed exact `438e416...` and each returned
  **PASS** with no P0/P1/P2 finding. The broad reviewer independently ran the
  corrected focused set `90/90`, runner self-tests `21/21`, and Chromium
  `26/26`; the targeted reviewer independently reproduced the one-test identity
  guard and the count/floor probe. Neither reviewer ran the full database suite
  or private package, and neither made an edit or operational action.
- Base-to-implementation Git object proof shows `procurement/src` tree
  `01b78c126549a576d3e182925a976e239a3ac84b`, `procurement/db` tree
  `5033259c8a99d49a5900dc2db224dbf30484cf1e`, and `procurement/config` tree
  `ecc9a177de316fa987f51c3079b8a8da25e3650e` at both checkpoints. The reviewed
  persistent-authority and acceptance-adapter designs remain exact blobs
  `362d37e9300a5ba7007bf5ca7308e09ad03d411d` and
  `1a5318f7163bac6942c95a4b904e9abf4e200740`. Thus every product/runtime,
  schema/migration/config, and reviewed-design byte remains unchanged from
  `6838ab34`; the final base-to-closeout delta adds only this handoff to the
  three implementation paths above.
- The private A1 package, report, and manifest were not rerun or regenerated in
  this test-only closure. Byte identity preserves the scope of the earlier
  writer-only private evidence; it is not a new replay or independent private
  verification. The approximately 96 MB self-contained report and previously
  measured approximately 1.397 GB peak-memory limitation remain. Off-host
  backup remains unproven.
- Packet B is accepted as a reviewed design suitable for scoping its first
  persistent implementation, not as migration or operational authority. The
  six owner policy questions and Shopify cost destination remain answered and
  were not re-asked. Four implementation/configuration details remain pending:
  the private identity provider and named-role assignments; the final
  owner-published independent initial-linkage evidence classes; whether a later
  separately approved service policy may execute eligible SKU requests
  unattended after the owner-confirmed first release; and actual
  cadence/validity/scope configuration for each distributor/book family.
- Read-only integration recommendation only: this branch is not a standalone
  patch for `main`; it descends from the still-unmerged Monday foundation,
  offline bridge, V5 reader, and real-A1 adapter lineage. Under a future explicit
  authorization, first select a fresh approved integration target and verify
  ancestry/conflicts, then integrate and review that dependency lineage in
  order before the Packet A/runtime-report corrections, Packet B design
  commits, this test-protection commit, and its closeout. Do not execute that
  recommendation, rebase this branch, or assume direct cherry-pick safety.
  `procurement/docs/PHASE_STATUS.md` remains unchanged because no phase or
  program milestone changed.
- Operational database connections/writes, Shopify reads/writes, mapping or
  price approvals/activations, CURRENT activation, supplier communication,
  orders/POs, deployments, PR creation/change/retry, merges, and integration
  actions in this closure: `0`. **Exact next authorization boundary:** owner
  review of this stopped test-only handoff. Any integration or persistent
  Packet B implementation requires a new explicit authorization.

### Claude review follow-up and owner policy design — OFFLINE CORRECTION COMPLETE / DESIGN ONLY

- This bounded follow-up preserves branch
  `codex/supplier-mapping-real-package-acceptance` at required checkpoint
  `9ef51a2b7166df9ed58bc72c3f82f57ea8caeb55`, tree
  `f3d563ac6b2d6d0b4f369fc57f96189831ab83d6`. Work is isolated on child
  `codex/supplier-mapping-review-policy-followup`. The policy-design commit is
  `db394295deafea53ac1d0eb944430b2d67b163ee`; the exact independently reviewed
  Packet A code/report candidate is
  `ea9c50841bcf48bfbb1b57f237231a229681fcfe`, tree
  `b075fb935036da156b936b82481112c7e06ee669`; and the subsequent design-only
  lineage/currency correction is
  `46c6eb41c6c93d8764f5cfcd5df637e86d7e7ca2`, tree
  `327ed93519e9c3240c3b9425db92ae1164b927ab`. The closeout commit containing
  this entry changes documentation only. `main`, PR #23, and the unmerged
  foundation history remain untouched.
- The owner records Claude's exact disposition as **APPROVE WITH NONBLOCKING
  FINDINGS**. Claude's reported focused result was `86/86`, startup `10/10`,
  and full suite 673 executed / 670 pass / 3 fail. All three bootstrap failures
  reproduced on the unchanged base. Claude did **not** run the private
  real-data reproduction or private-manifest verification. Therefore Claude's
  full suite is not described as green and no independent private replay is
  claimed. The earlier writer `673/673` and private results remain separately
  attributed writer evidence. The frozen Claude prompt in host-local evidence
  is not a response artifact; the owner's message supplies this accepted
  verdict.
- Packet A closes each accepted follow-up finding without changing Phase 4
  bootstrap safeguards: LOW-1 duplicate constant authority is removed; LOW-2
  requires all 12 A1 ledger source tables, exact materialization/counts, and
  canonical identities before report projection, and the renderer requires all
  six outer ledgers; LOW-3 makes deep 8-row gift and 249-row fixed-combo control
  totals explicit production preconditions with direct failure tests; LOW-4
  exercises safe and hostile `local_pdf_href` values through actual Chromium;
  LOW-5 simplifies the redundant file-count arithmetic. INFO-2 adds bounded
  100-result pagination with honest total/range/page state so all broad-search
  results are reachable. INFO-3 now says PDF page references are
  `RANGE_CHECKED_AGAINST_PINNED_DECLARATION_NOT_INDEPENDENTLY_PARSED`; PDF page
  counts were not independently parsed by this reader.
- Writer validation on the follow-up branch passed focused `89/89`, startup
  `10/10`, and the full safe harness `676/676` in 695.648 seconds, with zero
  failures, errors, skips, expected failures, or unexpected successes. The
  synthetic actual-browser audit passed `20/20`: 250/250 broad-search results
  were reachable as 100 + 100 + 50, only the valid PDF link became an anchor,
  JavaScript and raw/normalized/encoded traversal attempts remained inert, and
  HTTP(S) requests, runtime exceptions, and console errors were zero.
- Read-only reviewer `/root/final_code_review` independently checked exact
  commit `ea9c508...`, ran focused `89/89` and browser `20/20`, and returned
  `PASS` with no P0/P1/P2 finding. That reviewer did not run the private package
  or full suite. A separate design review found three documentation gaps in the
  first design: reversal lineage, authoritative currency when live `unitCost`
  is null, and the migration-only `ADOPT_EXISTING_BASELINE` event vocabulary.
  Commit `46c6eb4...` closes them by binding reversals to the current successful
  unreversed effective head, binding `shop { id myshopifyDomain currencyCode }`
  to cost preview/execution, and defining/testing baseline adoption. The same
  reviewer then rechecked exact commit `46c6eb4...` and returned `PASS`: all
  three findings resolved, with no remaining defect in the narrow scope. That
  review made no edits and ran no private data or operational Shopify action.
- The available private A1 input was re-read without rewriting source bytes.
  Both writer executions returned `REVIEW_ONLY_VALIDATED` and
  `REVIEW ONLY / NOT_APPROVED / NOT_IMPORT_READY`; the second exact replay left
  every output byte and mtime unchanged. The fresh excluded bundle contains
  report JSON 95,054,596 bytes, SHA-256
  `27a7ec0d1fc7ad0a5d426428f6ce24fd5d9ec65060b4d8c195c6eda796760b22`;
  HTML 94,690,398 bytes, SHA-256
  `cd0e24bb57229c076afca3857982a2a628ce6d83b8799af29aee0c18ed9d3d78`;
  and checksum manifest 343 bytes, SHA-256
  `87460521dac8133c0cd5bc5d8bf9617ba3bb5994786f0040f4969866a1b53e4c`.
  It projects 2,000 review batches / 14,823 offers and exact identities/counts
  for all 12 required ledgers. This is writer private evidence only. Commercial
  evidence remains outside Git.
- The approximately 96 MB self-contained report and previously measured
  approximately 1.397 GB peak-memory limitation remain. Off-host backup remains
  unproven. Browser and private checks establish bounded offline behavior only,
  not authenticated-server, deployment, production, mapping, price, purchasing,
  or Shopify acceptance.
- The revised persistent workflow design records the owner's six product
  requirements separately from engineering recommendations: one usual primary
  regular offer without deleting valid alternatives; one authenticated owner
  may separately confirm mapping and routine selection; policy-bound base-book
  carry-forward with monthly/seasonal/irregular schedules and scoped expiring
  deal overlays; exact evidence-based automatic mapping with append-only system
  provenance; private least-privilege access and separately confirmed cost,
  retail, and SKU sync; and guarded high-confidence primary-regular SKU
  writeback. The cost destination is Shopify InventoryItem Cost per item via
  `inventoryItemUpdate(input.cost)`, read back through `InventoryItem.unitCost`,
  for exactly one Shopify sellable unit. Quoted, received, invoiced, calculated,
  and selected costs remain separate. No averaging or implied field authority
  is introduced.
- The design keeps human-approved mapping, policy-approved mapping, chosen
  routine offer, supplier-price/carry-forward authority, owner-triggered cost
  or retail sync, policy-eligible SKU sync, and order approval/release as
  separately queryable states. It identifies exact canonical/config conflicts
  and proposes later lifecycle/migration amendments, but changes no runtime
  flag, schema, migration, OAuth scope, persistent table, route, recommendation,
  price state, or commercial record now.
- Four implementation details remain genuinely unanswered: the private identity
  provider and named-role assignments; the final owner-published independent
  initial-linkage evidence classes; whether a later separately approved service
  policy may execute eligible SKU requests unattended after the owner-confirmed
  first release; and actual cadence/validity/scope configuration for each
  distributor/book family. The six owner policy questions and Shopify cost
  destination are answered and must not be re-asked.
- Read-only integration plan: compare the preserved parent to this child, then
  review/cherry-pick only the exact reviewed commits in order onto a fresh
  future integration branch created from the then-approved target. Verify
  ancestry and conflicts without mutation first; do not rebase this child,
  merge current `main`, absorb unmerged foundation history, or create/modify a
  PR under this authorization. `PHASE_STATUS.md` is unchanged because no phase
  milestone changed.
- Operational database access/writes, Shopify reads/writes, mapping or price
  approvals/activations, supplier contact, PO/order actions, deployments,
  permission changes, PR changes/retries, new PRs, and merges: `0`.
  **Exact next authorization boundary:** owner and independent read-only review
  of this frozen child branch and its offline evidence. A later implementation,
  migration, permission deployment, test-store execution, recommendation
  cutover, or integration requires a new explicit authorization.

### Real sealed V5-DAYTIME-A1 package acceptance — REVIEW ONLY / NOT_APPROVED / NOT_IMPORT_READY

- This offline follow-on began at `2026-09-09T00:56:09Z` from required
  checkpoint `6528bc69b1a49c786d7a61fbf293989b6ec093f4`, tree
  `26670893ead77e49627693fca9b7e27108751a0b`. Work remained isolated on
  `codex/supplier-mapping-real-package-acceptance`. The approved scoped design
  is `7e57301bd2e4ee2c76245ece5ca1012396ce7601`, tree
  `a1d613655fc8bd4d1826cfe33e04e963b96831b6`; the exact material code/test
  candidate is `482b1e63d84bd4e76d8a75444d124d3e724b083d`, tree
  `a2546b23b3e932d5a7f5c4f774b4c4beaca58bc7`. Its eight-file implementation
  commit adds the exact A1 adapter and tests and updates only the existing
  offline reader, report, CLI, and test floor. Together with the design, the
  base-to-candidate delta is nine Python/Markdown files. It changes no schema,
  migration, canonical business rule, live route, production configuration,
  mapping, price, inventory, forecast, PO, Shopify, or deployment authority.
  The documentation-only closeout is the commit containing this entry.
- The R1 replacement wrapper is 386,533,606 bytes with SHA-256
  `5f8d07805f9cd83bf4421f6b355062188b04550d18adb207f60672b7b6604bce`.
  Independent receiving inspection found its 26 members safe and byte-exact;
  all 25 payload-manifest entries passed size/hash checks. The original root,
  seal, and addendum SHA-256 values are respectively
  `4eef2d6cfe6b89c94804a749be89d4848d48379bff1521f66cfb42d60d599f82`,
  `02e81308aad9a242a9606d3b53598a625032dff00e21f61dcd7f8980c3ddc4cc`,
  and `1e51bce76ea1afa02f9fcd8d7bb3d7d54fdae01c9bbb7b33b00b6aa4e31ca2f5`.
  The unavailable old monolith SHA-256
  `3a0bcdee8967aa51e1083f693d3e2fd39aa3ea83a7822cf2dc5cde9f7bc3ca09`
  is explicitly `not_expected_for_this_replacement`; it is not an R1
  acceptance prerequisite. The application reader receives only the portable
  directory, so its own replacement-transport state truthfully remains
  `NOT_EVALUATED_BY_PORTABLE_READER` rather than repeating external attestation.
- Before changing code, the exact checkpoint reader was run unchanged against
  the genuine package. It exited `2` with
  `NONCANONICAL_MANIFEST: portable root bytes are not canonical` in 1.407028
  seconds at 37,844 KiB peak RSS. The genuine revision intentionally uses
  sealed, pretty-printed raw root/seal bytes and a materially different
  120-table contract. The correction therefore adds an exact raw-root hash /
  package-ID / semantic-revision dispatch to a dedicated validator; it does
  not relax canonical handling for the synthetic portable or legacy V4/V5
  paths. Unknown or near-match packages still fail closed.
- The exact candidate verified five immutable sealed archives, all 2,853 inner
  members, all nine portable top-level files, 120 logical tables / 746,048
  rows / 139 parts, and all 2,684 embedded files. Namespace controls reconcile
  to `effective_v5` 52 tables / 691,311 rows / 70 parts, `v5_sidecar` 44 /
  36,222 / 45, and `daytime_addendum` 24 / 18,515 / 24. The reader preserves
  absent/null/false/zero distinctions, leading-zero and suffixed supplier
  codes, the unchanged 27-field normalized projection, comparison-parent
  separation, duplicate logical-name namespaces, explicitly reviewed nulls,
  and zero approval/import authority. It retains bounded lazy access only
  through already verified immutable archive snapshots.
- Structural and relational controls independently reconcile the original
  2,000-Variant cohort and separate 2,003-ID historical census (1,999 returned,
  four additions, one not returned without deletion inference), 38,032
  ordinary source offers, 76,896 ordinary tiers, 936 comparison parents /
  3,765 comparison rows, 80,661 normalized rows with exactly 27 fields, 2,000
  review batches / 14,823 displayed occurrences, 714 active requirements
  across 475 Variants and 120 requests, 20 owner decisions, 460 complete
  combos, 25 additive source overlays, and seven sibling reviews. All mapping,
  price, import-ready, selection, contact/send, mutation, database, Shopify,
  supplier, and order effects remain zero.

| Acceptance state | Exact result |
| --- | --- |
| R1 wrapper / transfer manifest | `PASS` as separate receiving evidence; application reader `NOT_EVALUATED` |
| Raw portable-file integrity | `PASS` |
| Complete effective-snapshot restoration | `PASS` |
| Structural replay / relationship validation | `PASS` / `PASS` |
| Ten separately transferred original PDFs | `PASS` for exact name, size, SHA-256, and page bounds |
| Three declared page-image bundles | `UNAVAILABLE_3_DECLARED_BUNDLES` |
| Original historical V4 patch replay | `UNAVAILABLE_EXACT_V4_BASELINE_REQUIRED` |
| Semantic review | `TARGETED_UNAPPROVED_REVIEW` |
| Mapping / price approval | `NOT_APPROVED` / `NOT_APPROVED` |
| Import readiness | `NOT_IMPORT_READY` |
| Genuine next-month supplier book | Not supplied; no real monthly comparison claimed |

- The final private bundle is
  `input/accepted-report-final-a1/{report.json,report.html,SHA256SUMS.json}`.
  JSON is 96,655,733 bytes, SHA-256
  `8374652283925fe89c8252e99e336586126bce2dbb8c14decc7700b42ed8e65a`;
  HTML is 96,293,128 bytes, SHA-256
  `37fb21c46b9d2eab6e2c077ea2cf7b3de3e60d355b3167adb1846458866e7514`;
  the checksum manifest is 343 bytes, SHA-256
  `9977553e983598a1b54a0ecbfa02e621e3d0c86ea226a489bf11b5e86357d904`.
  First publication took 309.486822 seconds; exact replay took 298.865084
  seconds. Both exited zero with empty stderr and 243-byte bounded stdout;
  every output hash and nanosecond mtime remained identical. Peak child RSS
  across the two executions was 1,397,300 KiB.
- Chromium 152.0.7977.64 rendered the actual self-contained `file://` HTML
  with CDP and host resolution blocking HTTP(S). It exercised all 2,000 unique
  Variant batches / 14,823 occurrences, exact Variant, supplier, SKU, and
  `Unfilled` search, occurrence detail, sidecar evidence, all six global
  ledgers, all 14,823 bound path-safe PDF links, and three representative local
  physical-page navigations. External anchors/HTTP requests, runtime
  exceptions, console errors, navigation errors, and loading failures were all
  zero. This proves offline file rendering only, not an authenticated server or
  production interface.
- Final focused validation passed `86/86` in 2.157 seconds; startup hardening
  passed `10/10` in 0.003 seconds. The one exact-final authoritative
  disposable-loopback PostgreSQL 16.9 run discovered, executed, and passed
  `673/673` in 711.303 seconds (724-second wrapper), with failures, errors,
  skips, expected failures, and unexpected successes all zero across the exact
  37-module floor. AST parsing of 97 Python files, pinned `uv 0.12.3` lock
  checking, diff checking, extension/private-generated checks, and added-line
  secret/private-literal scans passed on the clean implementation tree.
- Read-only same-model reviewer `/root/final_contract_report_review` found two
  grouped P1s in an earlier candidate: collapsed integrity/restoration result
  states and incomplete propagation/tests for the required three-part terminal
  label. After remediation it returned: `PASS — no remaining P0/P1/P2 findings
  in the second label-contract remediation.` This does not replace a
  Claude-specific review. The existing Claude credential remains unavailable;
  disposition is **REVIEW PENDING**, with the exact frozen prompt retained
  outside Git as `CLAUDE_READ_ONLY_REVIEW_PROMPT_482B1E6.md`. No login loop,
  OAuth bypass, or separately billed API was used.
- The persistent multi-offer authority design remains a proposal with six open
  owner decisions and no implementation under this task:

  1. Keep routine selection Variant-wide unless the owner deliberately chooses
     Variant-plus-vendor/channel scope; narrower scope permits simultaneous
     channel choices but changes existing uniqueness and recommendation
     semantics.
  2. Prefer distinct mapping and selection confirmations with least-privilege
     roles; allowing one owner for both reduces friction but weakens separation
     of duties.
  3. Require explicit validity/expiry and fail closed when a monthly book is
     missing; this prevents stale economics from becoming current but requires
     timely re-review.
  4. Do not bootstrap any verified single offer automatically. If an owner
     elects a bootstrap set, require an explicit fingerprinted batch review;
     the tradeoff is review effort for auditable authority.
  5. Use a private authenticated identity provider, server-derived actor
     identity, and per-action roles for list/detail/download/mapping/selection;
     this adds security administration but avoids shared-token or caller-
     asserted authority.
  6. Keep Shopify SKU writeback absent. Any future support needs a separately
     authorized scope, compare-and-swap preconditions, immutable audit, and a
     tested rollback; convenience does not justify silent identity drift.

- Host-local evidence is retained outside Git under
  `/home/runner/workspace/.ai-auth/codex/evidence/real-package-acceptance-20260909T005609Z`.
  It includes the unchanged-reader failure, final focused/startup/full/static
  evidence, exact publish/replay attestation, Chromium audit/trace, private
  report bundle, frozen Claude prompt, and a final hash manifest. Off-host
  backup is not proven. The follow-on closeout exceeded the contract's eight-
  hour execution window; this is a disclosed process limitation and creates no
  approval or exception. `PHASE_STATUS.md` is unchanged because no program
  milestone changed. PR #23 remains untouched, draft, historically non-green,
  and outside this branch.
- Production/development operational database connections or writes, Shopify
  calls/writes, mapping or price activations, supplier transmissions, orders or
  POs, deployments, `main` merges, PR changes/retries, and new PRs: `0`.
  **Exact next authorization boundary:** owner review of this frozen checkpoint,
  its evidence, and the six design decisions. Do not merge, deploy, approve,
  import, select, write back, contact a supplier, or order under this handoff.

### Daytime V5 supplier-review compatibility — REVIEW ONLY / NOT_IMPORT_READY / NO V5 PR

- The bounded Daytime execution began at `2026-09-08T11:30:17Z` /
  `2026-09-08T07:30:17-0400` in `America/New_York`. The private intake kit
  SHA-256 is
  `8a696f3a618c789bcc064ddf2f8468dabc2f588428cca2ed4215fd22de44ff73`;
  all nine members declared by its outer seal independently matched their byte
  counts and SHA-256 values. Bundled analysis code was inspected only as data
  and was not executed.
- The immutable Night 2 base is branch
  `codex/supplier-mapping-review-bridge`, commit
  `2a7192ff16c86630f01300f493560ccee8d2685f`, tree
  `6a6bf1fcecfd13f8b51ec1267411572a8799d34c`. Work proceeded only on isolated
  child branch `codex/supplier-mapping-v5-validation`; neither `main`, PR #23,
  nor G10 was merged into it. Design commit `48f5b355...`, initial
  implementation `5dffb755...`, intermediate remediation `72f2d12...`, strict
  completion remediation `f7edd300...`, and the final bounded HTML follow-up
  `bb0aaf33...` are retained in history.
- The exact frozen implementation/test/review candidate is
  `bb0aaf3312742d59a1937d8538e729c7b3a5da99`, tree
  `016e33dea31ad0b91ed4ccee7daf5657b4c615de`. Its 12-file delta from the
  Night 2 base consists only of four Markdown handoff/design documents, three
  review-only Python modules, one review-only CLI, three test modules, and
  test-runner floors. It changes no schema, migration, canonical rule,
  workflow, operational price, or production configuration. The final
  closeout commit changes documentation only; all non-document bytes remain
  identical to this candidate.
- The reader now handles the actual supplied V5 layout as an explicitly
  versioned, fail-closed diagnostic format and retains V4.1 compatibility. It
  validates manifests, table profiles, nine patch streams, the 17-row locator
  correction inventory, native types/presence, joins, source hashes, and zero
  authority. The code-owned portable transport reconstructs canonical JSONL
  across sealed ZIP shards and rejects mixed roots, self-authorized patch
  fields, spoofed lineage, empty source evidence, and declared-versus-row scope
  contradictions. A complete synthetic transport is software evidence only,
  never commercial replay or approval.
- The actual V5 archive has 201 members with all 200 manifest-declared members
  verified and exposes 53 diagnostic tables. Exact V4.1 predecessor,
  workbook, and developer-packet hashes verify. Package integrity/schema and
  V4.1/locator patch binding are `PASS`; locator overlay and V4-to-V5 replay are
  `BASELINE_REQUIRED`; source availability is `SOURCE_EVIDENCE_REQUIRED`;
  semantic review is `REVIEW_REQUIRED`; approval is `NOT_APPROVED`; import
  readiness is `NO`. The actual comparison is `NOT_COMPARABLE` with every
  change-claim list empty.
- Seven evidence prerequisites remain unavailable: the exact V4 baseline,
  original supplier PDFs, an actual portable snapshot root, three indexed
  source-page archives, and unchanged-artifact source bytes. The supplied
  controls nevertheless reconcile: original cohort 2,000; current census
  2,003 = 1,999 returned + one not returned + four additions; 14,812 source
  occurrences across 1,886 families, including 1,796 multi-offer families;
  110 conditional gifts; 249 fixed-combo components; 799 dependencies with
  714 active across 475 variants; and 308 normalized review rows. Mapping,
  price, and import approvals are all zero.
- The code-owned synthetic portable fixture returns `STRUCTURED_REPLAY` with
  structural/source checks `PASS`, but remains `SIMULATED`, review-required,
  unapproved, and not import-ready. The final P1 remediation binds lineage to
  code-owned test anchors, derives and checks supplier/period/channel/territory
  scope against reconstructed rows and source evidence, and distinguishes
  locator patch binding `PASS` from base-backed locator replay
  `BASELINE_REQUIRED`.
- Strict completion remediation adds a typed unique-row locator validator in
  the real replay path; bounded reviewable gift/combo sidecar projections;
  hard-coded independent known answers for all eight supplied synthetic layout
  boundaries and all 12 simulated next-month cases; missing-sidecar,
  wrong-order, duplicate-locator, and interrupted-replay challenges; and an
  explicit simulation marker in JSON and HTML. It does not create a mapping,
  selected offer, tier, price, or operational action.
- Final actual report JSON is 23,614,092 bytes with SHA-256
  `35c5551a642b52bc02a91b1fa6164d61219e84e85bb6cacc53acf047c6941f93`;
  its bounded tabular HTML is 137,164 bytes with SHA-256
  `c99d7aae9b1dfa7777411969e5ef9ad482659a8d2401e5fd8e3ad0c6e3d4a7cc`.
  CLI execution took 29.723974 seconds with peak RSS 335,640 KiB. Synthetic
  JSON/HTML are 32,531/6,850 bytes with SHA-256
  `fa20cad453d671deb0389ade982cb4f16079fe39fa22c1d52efb9a1829f73ce1` /
  `38166d89ff7c7a69fe650691ce938383ab75e4882bac06c83e97474b833223a6`.
  A synthetic self-comparison is explicitly simulated and has JSON/HTML hashes
  `fdd579a932cdc5da00a998fb029f53230b860cee555f587ac3906c265a82fdb5` /
  `ecc91c1e1dd80acc77f428fba0a082b5816fe41b9a179a4a2788d10beeb057f5`.
  Chromium 152 rendered all three local `file://` reports with networking
  disabled and exposed `Simulated: yes` in the comparison DOM. This is local
  report rendering, not started-server or production-browser acceptance.
- Fabricated scale evidence replays 12,000 baseline rows plus 120 replacements
  and 80 appends to exactly 12,080 rows, including exact second-replay
  idempotency and unchanged-baseline proof. A separately instrumented run
  measured 10,554,020 peak Python-tracked bytes in 34.266422 seconds; its outer
  process took 36.302799 seconds with peak RSS 49,896 KiB. Older 220 MB/48 MB
  reports and prior `final-v*` evidence remain superseded diagnostics.
- Final focused pure validation passed `61/61` (package `15`, V5 `16`, mapping
  `30`). Startup hardening passed `10/10`. The authoritative
  disposable-loopback PostgreSQL 16.9 run discovered, executed, and passed
  `648/648` in 842.975 seconds across 36 registered module floors; failures,
  errors, skips, expected failures, and unexpected successes were all zero.
  Its wrapper exited zero after 858.882607 seconds with peak RSS 138,388 KiB.
  The net `+25` from the distinct 623-test Night 2 baseline is nine additional
  mapping-review tests plus 16 V5 tests; no integration merge supplied tests.
  Pinned `uv 0.12.3` lock validation, Python compilation/AST parsing, exact
  floor discovery, changed-file secret/private-data scans, and final diff
  checks passed.
- A read-only same-model Codex adversarial reviewer (`/root/v5_adapter_review`,
  GPT-5 family) reviewed intermediate snapshots and drove fail-closed fixes. A
  final read-only same-model reviewer (`/root/final_completion_reaudit`) then
  reviewed exact `bb0aaf3...` / `016e33d...`, independently ran `61/61`, and
  returned PASS with no concrete P0/P1. That does not satisfy a Claude-specific
  review. The prior Claude Code OAuth session remains expired, so Claude
  disposition is **REVIEW PENDING**; no OAuth workaround or separately billed
  API was used. A precise frozen-candidate Claude prompt is retained outside
  Git as `CLAUDE_READ_ONLY_REVIEW_PROMPT_BB0AAF3_TEST_DATA.md`.
- Host-local test evidence is retained outside Git under
  `/home/runner/workspace/.ai-auth/codex/evidence/daytime-20260908T113017Z`.
  Current report directories are `actual-v5-bb0aaf3-report-test-data/`,
  `synthetic-portable-bb0aaf3-report-test-data/`, and
  `synthetic-portable-bb0aaf3-compare-report-test-data/`; current Chromium
  evidence is `browser-bb0aaf3/`.
  The final evidence verifier and SHA-256 manifest cover report, browser,
  focused, suite, startup, static, scale, Git, and cleanup evidence and identify
  current versus superseded files. Off-host backup is not proven.
- PR #23 remains a separate draft integration concern: base
  `f308ac666a2377f540e528bc873463daecc20cf8`, source
  `ec71fe9c5a6f13832a8cad65b065be9747010486`, and synthetic merge
  `f7bbb45a31953eccd4ec5016269057e9e2c003d3`, tree
  `543be91aee06386b7889a1fc4198eaafe89e74df`. GitHub run `34185466802`
  was pull-request attempt 1; startup passed but its full suite exited 1 after
  959 seconds. The public API reported the draft PR mergeable with state
  `unstable`; detailed logs remain admin-only (`403`), its sole annotation is
  generic, and no artifact establishes a cause. The raw API payload was not
  retained, and use of the synthetic merge as the remote checkout is inferred,
  not directly proven. One exact local synthetic-tree reproduction passed
  startup `10/10` and suite `599/599` in 787.161 seconds with every abnormal
  counter zero. Local green is not green GitHub CI; there was no retry or PR23
  change, and its public body remains stale because update credentials were
  unavailable.
- The next-packet design at
  `docs/superpowers/specs/2026-09-08-persistent-multi-offer-mapping-authority-design.md`
  proposes append-only review intake/decision/selection events, one mutable
  selected-offer head, and a reviewed shadow cutover from
  `EXACTLY_ONE_ACTIVE_STANDARD_OFFER_REQUIRED`. It keeps mapping approval,
  price approval, and Shopify SKU writeback separate. All six owner decisions
  in that design remain open; no schema, migration, UI, approval, selected
  offer, price promotion, or cutover was implemented.
- Historical process evidence is not rewritten as success: durable checkpoints
  at 11:30, 13:04, 14:15, and 15:40 exceeded the requested approximate
  30-minute cadence; K6 design-first timing is not independently provable
  because design and some implementation appeared in one commit; and focused
  review logs before the final run were summary-only. These are disclosed
  process limitations, not product approval or grounds to weaken a blocker.
- Actual portable bytes, the V4 baseline, original PDFs/source bundles,
  unchanged source bytes, a genuine next-month book, authenticated private
  caller, persistent mapping authority, current-price approval, and production
  integration remain unresolved. Phase 4 stays open/preflight-pending; Phase 5
  remains complete; Phase 6 remains authorized but paused; CURRENT/FUTURE,
  readiness, mappings, prices, and PO state are unchanged.
- This is an offline engineering checkpoint only. This week's orders remain
  owner-handled and out of scope. Production/development operational database
  connections/writes, Shopify calls/writes, mapping/price activations, supplier
  transmissions, orders/POs, deployments, main merges, and V5 PRs: `0`.
  **Exact next action:** ChatGPT/owner review of this frozen V5 checkpoint and
  host-local evidence; no merge or operational action.

### Night 2 offline supplier-mapping review bridge — REVIEW ONLY / NOT_IMPORT_READY

- The bounded Night 2 execution began at `2026-09-08T03:35:50Z` /
  `2026-09-07T23:35:50-0400` in `America/New_York`; the final validation and
  handoff remained inside the eight-hour contract window.
- Packet A integrated exact `main`
  `f308ac666a2377f540e528bc873463daecc20cf8` into the PR #23 feature
  branch with history-preserving merge commit
  `ec71fe9c5a6f13832a8cad65b065be9747010486`, tree
  `543be91aee06386b7889a1fc4198eaafe89e74df`. Only
  `docs/CODEX_HANDOFF.md` required manual conflict resolution; both the Monday
  and main G9 histories were retained. Local exact-merge validation passed
  `599/599` plus startup `10/10`.
- PR #23 remains draft and frozen. Configured pull-request CI run
  `34185466802` passed startup, but its full-suite step exited `1` after 959
  seconds. The public API exposes no diagnostic beyond exit code 1 and the
  detailed log endpoint requires repository-admin rights. It was not retried
  and is not green. No PR merge, auto-merge, workflow change, or branch-
  protection change occurred. GitHub created synthetic pull-request merge
  `f7bbb45a31953eccd4ec5016269057e9e2c003d3`, tree
  `543be91aee06386b7889a1fc4198eaafe89e74df`, with parents exact main then
  `ec71fe9...`; because detailed logs returned `403`, its use as the Actions
  checkout is inferred from workflow semantics rather than directly proven.
  The public PR description still names the pre-integration `88bf800...`
  checkpoint and says the conflict/CI are pending; GitHub metadata credentials
  were unavailable, so it could not be corrected. Repository handoff evidence
  below is current, but the stale reviewer-facing PR body and unexplained
  non-green CI remain Packet A release blockers.
- The separate branch `codex/supplier-mapping-review-bridge` was therefore
  based on the contract-authorized verified fallback
  `88bf800708881e5801a51d0cb165e84e8c8cf198`, tree
  `54357c11531018c49bfc4035dfe40d9858c1f788`. Its final implementation
  checkpoint is `ecc1835dc025c21c9c0e9c5879328a01b81c04dd`, tree
  `6eaf41bfe0eb62afa7cfbd379d13bc1456a8dc11`.
- The bridge adds a bounded directory/ZIP review-package reader, raw and
  canonical hash validation, exact typed CSV sidecars, fail-closed joins and
  patch replay, occurrence-preserving offer-family reports, candidate monthly
  comparison, escaped deterministic HTML/JSON, and a database-free CLI whose
  default is no-write dry-run. Explicit output uses atomic no-replace
  publication and exact replay. Code-owned V4.1 table contracts prevent a
  patch from authorizing its own fields; strict identity, type, count, join,
  hash, replay, archive, and authority guards fail closed. It does not call or
  modify mapping, price, readiness, inventory, forecast, PO, Shopify, or
  deployment authority. Its human HTML is a bounded escaped summary rather
  than a raw JSON dump; full canonical detail remains in `report.json`.
- Final focused validation passed `36/36` (`21` mapping and `15` package).
  Startup hardening passed `10/10` in 0.003 seconds. The one authoritative
  final suite discovered, executed, and passed `623/623` in 643.625 seconds
  across 35 registered modules; failures, errors, skips, expected failures,
  and unexpected successes were all zero. Compilation, pinned lock, exact
  discovery/floors, diff, generated/private-extension, secret-prefix, and
  operational-call/import checks passed.
- Independent read-only reviews found concrete integrity and semantic P1s in
  earlier snapshots. After bounded remediation, the prior exact five-file
  snapshot received a targeted independent PASS. A strict completion audit
  then identified the raw-JSON HTML, explicit SKU-reuse/round-trip coverage,
  and a private classification literal; commit `ecc1835...` corrected all
  three without changing operational code. Its targeted independent re-review
  returned PASS with no concrete P0/P1 and independently reran `36/36`.
  The exact private not-returned value is now preserved only from runtime
  evidence; public code requires one nonblank textual ID and cohort arithmetic
  without embedding the private status association.
- The contract-requested Claude Code review was attempted once against frozen
  head `1df36b3ce33ce2f2426fd0d7bb72d668e45a906d`, tree
  `4f90f2b87cf1fe8cb0770ace66d8e6f07b9d02d0`, with only read/search tools
  permitted. Claude Code `2.1.227` exited before reviewing because its OAuth
  session was expired and could not be refreshed. Its disposition is therefore
  **REVIEW PENDING**, not approval; no OAuth workaround or paid API was used.
  The outside-Git attempt record has SHA-256
  `26fe5bce614ace923093f39a549fd7c657662d8c73ad3ff0a08d96c8458cfd6c`.
- The supplied private V4.1 delta ZIP contains 35 members including its hash
  manifest; all 34 declared members verified. The tool reproduces the supplied
  typed 27-column delta view, reconciles 1,302 companion patches, 5,172
  workbook patches, 189 unchanged-artifact records and the exact 2,000/2,003
  cohorts, and reports exactly `BASELINE_REQUIRED`. The exact 389 MB V4
  baseline archive, original supplier PDFs, Tier/source registry adapter, and
  exposed/effective projection proof were not supplied, so no complete patch
  replay, whole 80,661-row claim, or purchasing-ready result is made. Even a
  future twelve-table mechanical replay remains `SOURCE_EVIDENCE_REQUIRED`.
  Real mapping approvals, current-price approvals, application IDs, and
  import-ready rows remain zero.
- Private kit bytes, commercial rows, and rendered reports remain outside Git
  under
  `/home/runner/workspace/.ai-auth/codex/evidence/night2-20260908T033550Z`.
  The current directory report is
  `v4_1-review-only-report-ecc1835-test-data`; its concise HTML is 9,254 bytes,
  contains six tables and no raw JSON `<pre>`, and has SHA-256
  `4fb69ebabe2c55f5491d5f993d24b69232fffa440e4c7612a34a70386cfa20ed`.
  Its report JSON SHA-256 remains
  `7f4f0adb18d0c2f3c99a6dbe26a35de22ea58a9d01c10b752b45313cf43f2fb9`.
  ZIP-input parity is retained separately; after removing only the deliberately
  different source-path field, both semantic reports hash to
  `fb4d74f468148b6f646ed65b73b965d4cc911b82588ccaa637795ff802f29437`.
  `ecc1835-validation-test-data/SHA256SUMS_TEST_DATA.txt` verifies nine current
  remediation/report/supplement files and has SHA-256
  `38150950ee5baa7103b6c4cb9e8e525477f77fa0b2d7d4405783fa2695e79f5f`.
  The supplement proves the private workbook's exact G01–G21 sequence and
  review-only routing, and proves the actual partial delta comparison returns
  `NOT_COMPARABLE` with zero invented change claims.
  Older pre-remediation report directories are not current evidence. The
  current evidence is host-local; off-host backup is not proven.
- Process disclosure: three read-only child agents were briefly live at once,
  exceeding the contract maximum of two; one was immediately interrupted.
  Root remained the sole writer, no child made a repository/DB/network
  mutation, and the final independent reviewer classified the deviation as
  documentation-only rather than a code-verdict defect.
- **Next integration proposal, not authorization:** independently review a
  minimal immutable mapping-decision/selected-offer schema and private UI;
  retain every rejected/alternate occurrence; separately design guarded
  initial CURRENT bootstrap/FUTURE rollover and supplier-specific licensed
  parser fixtures. Do not weaken `EXACTLY_ONE_ACTIVE_STANDARD_OFFER_REQUIRED`
  before that reviewed selection authority exists.
- **Exact next authorization boundary:** ChatGPT/owner review of the frozen
  bridge candidate, its completed targeted independent review, and the pending
  Claude review limitation. No bridge PR, application integration,
  schema/UI change, mapping/price approval, import, or operational action is
  authorized by this checkpoint.
- This is an offline engineering checkpoint only. This week's orders remain
  owner-handled and out of scope. Production/development operational database
  connections/writes: `0 / 0`; Shopify calls/writes: `0 / 0`; mapping/price
  activations, supplier transmissions, and real PO actions: `0`.

### Emergency Monday offline draft-PR/CI checkpoint — NOT PRODUCTION READY

- Independent review originally returned REQUEST CHANGES on implementation commit
  `4b342cf67ec1d488a2f84433042a468609624d84`, tree
  `01a451f66ca8ee8d3aaad57090d00de201f30a1c`. The branch entered remediation at
  documentation head `3aed22dd09f951b27f30e04517fd3fd104f99dcd`, tree
  `8574d92621d8f265deba5f740d49f94ab84920c9`.
- Exact reviewed and tested source candidate:
  `e59ea665408cb881f25cff995cc2a6957fa59f94`, tree
  `e528fa3ff9cc7a3e13758075c7b8e98b3d5a2dce`, on
  `codex/emergency-monday-procurement-mvp`. The material P1 implementation commit
  within that candidate is
  `dda6b0986710f032f05f50273527af160cacde5c`, tree
  `6fc845669afa056854b9306d3cf05074fa57afe3`. That exact reviewed source
  candidate inherited the pre-authorized emergency history from `1920a16`
  before the ordinary Packet A integration of exact `main`
  `f308ac666a2377f540e528bc873463daecc20cf8` into this draft-PR branch.
- P1-1 is fail-closed with one full requested-variant manifest/fingerprint
  across prepare/replay/preview/confirm/build. Original blocked-input exceptions
  remain immutable; an append-only, exact-fingerprint RUN_ONLY
  `ACKNOWLEDGE_AND_EXCLUDE` action records actor/timestamp/reason and never
  changes global facts or creates eligibility. REJECT remains separate.
- P1-2 uses the expressly authorized simpler fallback: one active RUNNING
  Monday Procurement run per business date, backed by service precheck,
  PostgreSQL uniqueness, and DRAFT/RUNNING lifecycle triggers. A failed
  pre-build run releases the date; a built DRAFT keeps it. Supersession was not
  implemented and DRAFT remains excluded from trusted incoming.
- P1-4 restores vendor scope: incomplete vendors keep VENDOR FAIL/blocking
  evidence while mixed global coverage is WARN/nonblocking. A genuine global
  PASS is accepted, but WARN cannot replace missing vendor evidence. Migration
  013 repairs legacy persisted summary state without inventing vendor PASS.
- P1-5 uses one temporary owner-reviewable policy in `rules.toml`: strict-above
  `2.0x` frozen raw baseline units or strict-above `30.0` resulting days of
  supply is MATERIAL. Exactly-at values remain NORMAL; positive edits from zero
  baseline/forecast are MATERIAL; no quantity is capped. Material edits require
  a separate append-only confirmation bound to the exact run, recommendation,
  input/preview fingerprints, and quantities. Actor, database timestamp, and
  reason are audited; immutable evidence records the policy, inventory/days,
  and incremental/final cash. Python and SQL independently enforce the same
  rounded classification.
- P1-3 remains an explicit owner decision. No positive loose-fee meaning was
  guessed. Any required positive-fee loose quantity becomes
  `LOOSE_UNIT_FEE_SEMANTICS_UNCONFIRMED`; Python/SQL/upgrade guards reject it.
  Case-only orders and confirmed zero-fee loose orders may continue when all
  other facts pass.
- The emergency service remains `INTERNAL_DRAFT_ONLY`. Seven Monday route/method
  pairs cover list, prepare, detail, blocker exclusion, review, DRAFT build, and
  artifact download; none provides FINAL, release, import, Shopify, supplier
  transmission, or production mutation. Review-token equality authorizes the
  operation but does not authenticate the caller or entered actor; verified
  private caller authentication remains a production prerequisite.
- Exact implementation validation provisioned/destroyed loopback PostgreSQL
  16.9 `procurement_test`: Monday `54/54`; readiness `21/21`; vendor rules
  `16/16`; PO ledger compatibility `35/35`; affected surface `218/218`; full
  authoritative suite discovered/executed/passed `587/587` in 842.923 seconds.
  Failures, errors, skips, expected failures, and unexpected successes were all
  `0`, and all 33 registered module floors passed. Startup hardening passed
  `10/10`; compilation, pinned `uv 0.12.3` lock, shell syntax, diff, secret,
  generated/binary, and forbidden-runtime-call scans passed.
- Hard-coded independent boundaries prove `5/6/7` units from baseline 3 are
  NORMAL/NORMAL/MATERIAL at `1.6667x/2.0000x/2.3333x` and `$50/$60/$70` final
  cash; `29.99/30.00/30.01` days are NORMAL/NORMAL/MATERIAL; raw `30.004`
  rounds to `30.00` consistently; and a `1000x` edit is MATERIAL at
  `$30,000.00` final / `$29,970.00` incremental cash.
- Claude independently re-reviewed the completed candidate and returned
  **APPROVE WITH NONBLOCKING FINDINGS**. Its independent validation passed the
  full suite `587/587` and startup hardening `10/10`; failures, errors, skips,
  expected failures, and unexpected successes were all `0`. ChatGPT accepts
  this as code-review evidence, not as merge, production, or policy approval.
- The preserved nonblocking findings are: **N-1**, the database guard contains
  the exact exclusion `run_id` check but the Python-side defense-in-depth check
  is absent; **N-2**, material confirmation is a distinct action and not a
  second-person requirement; **N-3**, days-of-supply classification uses the
  canonical rounded value; **N-4**, material-policy changes invalidate in-flight
  runs; **N-5**, a targeted positive CASE-minimum arithmetic assertion remains
  to be added; and **N-6**, confidential Monday GET/list/detail/download
  surfaces still need verified caller protection.
- Codex separately completed the authorized local started-server/browser
  acceptance on the exact source candidate using synthetic data, loopback
  PostgreSQL 16 `_test` resources, Uvicorn, and Chromium. All `48/48` browser
  assertions and `144/144` database/download/ZIP assertions passed. The one
  DRAFT and one line reconcile `$20.02` merchandise plus `$5.00` fee to
  `$25.02`; two artifacts and one packet event were preserved; the packet has
  12 entries with a valid internal manifest; replay was idempotent; and the
  server, browser, listeners, and disposable database were stopped.
- That evidence remains host-local and outside Git at
  `/home/runner/workspace/.ai-auth/codex/evidence/monday-started-server-e59ea665-20260907T180925Z`.
  `SHA256SUMS_TEST_DATA.txt` contains 53 records covering every other retained
  file and has SHA-256
  `fe6d601746de858f733731ee2834b9134b84735d243d98269624a14ffec01cd0`;
  `ACCEPTANCE_REPORT_TEST_DATA.md` has SHA-256
  `b4bad03c7f885221e0594c7163a74cecb2bf2e598e654e7589813cb845fe7887`.
  Off-host backup is not proven. The deleted pre-remediation `/tmp` sample is
  not current evidence.
- Owner decisions remain required for the temporary `2.0x`/`30.0 days` policy,
  positive loose-fee application semantics, and any future supersession design.
  Real current sales, same-day inventory, open orders, vendor facts,
  mappings/packs, and CURRENT prices remain unproven. This week's orders are
  explicitly out of scope and are being handled separately by the owner.
- Deferred P2 items remain explicit: trusted-write-role artifact semantics,
  human-interpreted blackout/special-rule text, synthetic `_test` sales fixture
  authority, native Shopify CSV, App Storage/private access/auth,
  Nix/runtime/dependencies, backup/restore, real migrations, production/private
  browser and shadow-mode acceptance, and disabled strategic forward buying.
  The accepted local started-server/browser exercise closes only that offline
  acceptance gap.
- This remediation changes no formal phase completion. Published-production
  Phase 4 remains OPEN and formal Phase 6 remains owner-authorized but PAUSED.
  Production database connections/writes: `0 / 0`; Shopify calls/writes:
  `0 / 0`; FINAL/release/transmission/real-money actions: `0`.
- **Historical correction-branch boundary:** keep PR #23 draft, obtain the existing
  configured CI on the history-preserving integration if it passes local
  integration validation, then stop for ChatGPT PR/CI review. This is an
  **OFFLINE DRAFT-ONLY FOUNDATION — NOT PRODUCTION READY**. No merge,
  deployment, republish, production connection, Shopify action, supplier
  communication, or PO release is authorized.
- **Historical supplier-QA boundary:** the formerly stated documentation/draft-PR/CI boundary was completed by
  Night 2 Packet A and is recorded above. PR #23 now awaits ChatGPT/owner
  review of its non-green CI; no retry, source change, merge, deployment,
  republish, production connection, Shopify action, supplier communication, or
  PO release is authorized.

### G9 read-only published-production preflight mode — IMPLEMENTED / AWAITING INDEPENDENT REVIEW

- G9 began from authoritative `main`
  `1920a16a6dc13a1b4357315f5049b938cbe7c0e2`, tree
  `8de8b332ff71e353a359d8f02bf2c5a4f76cf446`, on dedicated branch
  `codex/phase4-production-preflight-mode`. Implementation commit
  `353acb72f9184523ce6327c70426b020574c8885`, tree
  `52810e629d9c8fb3142672c27d18c1ae3f08148e`, changes only the corrective
  executor, its immutable bootstrap, the focused corrective test module, and
  the fail-closed test-count floor.
- The executor now accepts an explicit, non-abbreviated `--preflight-only`
  mode. It still completes the existing deployment, authorization, manifest,
  clean-Git, exact-SHA/tree, and database-target checks, then uses the existing
  read-only classifier. It succeeds only for exact
  `A_FROZEN_PRODUCTION_BASELINE`; States B, C, D, E, partial, drifted, or
  unknown states fail closed. The branch returns before construction or entry
  of the mutation-stage loop.
- A fresh `REPEATABLE READ, READ ONLY` snapshot re-attests exact State A and
  reports the database identity, NULL transaction IDs before and after the
  evidence reads, all six frozen protected fingerprints, all seven canonical
  readiness rows, exact migration markers through 006, migration 007 absent,
  no partial terminal schema, exact PRE-007 semantic hash
  `cf7e091c334c3a78e9ced12731025b2b7d08529cdf34e6cbe3818b85df36253a`,
  State-A source/resolution/sales/decision/exclusion/alias counts, zero
  residual `phase5_ui_%` schemas, and purchase orders / lines **0 / 0**.
  Output contains only presence booleans for the two review-token environment
  names and for `DATABASE_URL`; it never emits their values or claims that the
  URL was Replit-injected.
- Structural dispatch tests prove the original-manifest, migration-007,
  terminal, terminal-no-op, rebuild, and canonical sales re-resolution/
  finalizer paths are unreachable in preflight mode. Real disposable-database
  tests additionally prove exact before/after database snapshots, stable
  readiness/fingerprints, NULL XIDs, stale-classification rejection, and
  failure before mutation for States B-E and material count, fingerprint,
  marker, semantic-schema, and residual-fixture drift.
- The reviewed bootstrap keeps the exact immutable Nix interpreter and Git/
  PATH isolation boundary. Its original two-argument behavior is unchanged.
  A third argument is accepted only when it is literally `--preflight-only`;
  malformed, abbreviated, environment-selected, or additional arguments fail
  before clone or Python execution. The flag is forwarded exactly once as a
  source-coded literal, never through `$@`, `eval`, PATH discovery, an
  interpreter fallback, or a caller-controlled environment value.
- Deterministic validation passed: complete corrective module **70/70**;
  complete Phase 4 suite **212/212**; Phase 5 **22/22**; startup hardening
  **10/10**; and the authoritative full suite **397/397**, with failures,
  errors, skips, expected failures, and unexpected successes all exactly zero.
  Pinned `uv 0.12.3` lock verification, Python compilation, `/bin/sh` bootstrap
  syntax, `git diff --check`, added-line credential-pattern review, and tracked
  generated-artifact/cache scan also pass. All PostgreSQL validation used an
  explicitly validated disposable loopback PostgreSQL 16.9 database named
  `procurement_test`; ordinary production `DATABASE_URL` was never fixture
  authority.
- This implementation has not been run in a Scheduled Deployment or against
  published production. Actual deployment ID/status, Replit injection
  provenance for `DATABASE_URL`, immutable-Nix viability in that deployment
  image, and actual `neondb` State-A evidence therefore remain **STOP /
  UNPROVEN** until a separately authorized runtime preflight. Production
  database connections/writes: **0 / 0**. Shopify calls/writes: **0 / 0**. PO
  actions: **0**. Published-production Phase 4 remains **OPEN** and Phase 6
  remains **OWNER AUTHORIZED but PAUSED**. The separate paused
  `codex/emergency-monday-procurement-mvp` workstream remains untouched by G9.
- **Historical G9 boundary:** this section records the main-side G9 checkpoint
  merged into the draft-PR branch. It does not authorize G10 invocation,
  deployment, production connection, correction execution, Shopify access, or
  any PO action.

### PR #20 post-merge checkpoint — MERGED / CI PASS / RELEASE PREFLIGHT PENDING

- Corrective published-production reconciliation PR
  [#20](https://github.com/Vedang1998/Buffalo-Procurement-System/pull/20)
  merged successfully using a normal two-parent merge commit. Pre-merge
  `main` was `631bd95e2680b1fcdba80a39f52669d83c8e93ac`; the approved PR head was
  `946623bc59fbfa8b0c6abce7b5f1bf9c35ac2691`; and that PR's merge commit
  was `74d864ab46df3bdd0f5aede510aa0c6d62ffbfeb`, tree
  `ce728ec4016cd68be63c1563453838427f556579`.
- Exact-head pull-request CI run `34006299559` was **completed / success** on
  the approved PR head. Exact post-merge `main` push CI run `34007212711` was
  also **completed / success** on the merge commit. Startup hardening passed
  **10/10** and the full deterministic Procurement suite passed **385/385**,
  with failures, errors, skips, expected failures, and unexpected successes
  all exactly zero.
- Corrective implementation, authority, independent review, merge, and CI
  gates are complete. Published-production Phase 4 remains **OPEN** because
  production execution and independent post-action reconciliation have not
  occurred. Phase 6 remains **OWNER AUTHORIZED but PAUSED**.
- Production database connections/writes so far: **0 / 0**. Shopify
  calls/writes: **0 / 0**. PO actions: **0**.
- **Exact next action:** ChatGPT-controlled final published-production release
  preflight before any mutation. That preflight must verify, without exposing
  secret values:
  1. exact reviewed `main` SHA/tree and successful CI;
  2. the production Scheduled Deployment environment supports the exact
     reviewed bootstrap;
  3. the exact approved Nix Python exists and passes every reviewed
     non-writability, type, and executable check;
  4. `RECONCILIATION_REVIEW_TOKEN` and `PHASE4_REVIEW_TOKEN_INPUT` are present;
  5. no manually defined production `DATABASE_URL` exists and Replit injects
     its environment-specific production URL;
  6. the actual target is `neondb`, PostgreSQL 16, schema `public`, and the
     first identity query has a NULL transaction ID;
  7. published production still matches the frozen pre-correction State A
     counts and fingerprints;
  8. migration markers are the exact pre-007 set;
  9. migration 007 is absent;
  10. the actual PRE-007 semantic signature is exactly
      `cf7e091c334c3a78e9ced12731025b2b7d08529cdf34e6cbe3818b85df36253a`;
  11. purchase orders / lines remain **0 / 0**.
  Any mismatch must stop before mutation.

### Historical G8 PR CI timeout remediation — SUPERSEDED BY SUCCESSFUL EXACT-HEAD CI AND MERGE

- Corrective published-production reconciliation PR
  [#20](https://github.com/Vedang1998/Buffalo-Procurement-System/pull/20)
  was opened from `codex/phase4-published-production-reconciliation` at the
  independently approved head
  `15129704817cc48c1abc5d267f4dc4b45f3cc9d3`, tree
  `dee3f4d3257a637360e3630f737dd72a9e553573`, against exact `main`
  `631bd95e2680b1fcdba80a39f52669d83c8e93ac`.
- Exact-head pull-request CI run `34004231407` was **completed / cancelled**
  on both attempts because the workflow's fixed 10-minute job timeout was
  insufficient for the expanded deterministic suite. Attempt 1 nevertheless
  completed the authoritative runner and emitted **385/385 PASS**, zero
  failures, errors, skips, expected failures, or unexpected successes, and
  `OK` in 583.503 seconds immediately before GitHub cancelled the overall job.
  Attempt 2 reached the same job timeout without reporting a test failure.
  The formal GitHub CI gate therefore remains **UNSATISFIED**; the cancelled
  run is not accepted as passing CI.
- The only workflow change raises `timeout-minutes` from **10** to **20** to
  accommodate normal hosted-runner variance. The suite, job structure,
  dependency lock, startup hardening, and all material corrective runtime,
  database, bootstrap, migration, fixture, identity, readiness, Shopify, and
  PO implementation files remain byte-identical to the independently approved
  head above.
- Production execution remains unauthorized. Production database
  connections/writes: **0 / 0**. Shopify calls/writes: **0 / 0**. PO actions:
  **0**. Published-production corrective Phase 4 remains **OPEN**; Phase 6
  remains owner-authorized but **PAUSED**.
- **Exact next action:** fresh pull-request CI on the workflow/docs-only head,
  followed by ChatGPT verification of the narrow delta, exact-head CI, and
  byte-identical material implementation before any merge authorization.

### G7 semantic-signature provenance remediation — IMPLEMENTED / AWAITING INDEPENDENT RE-REVIEW

- Independent adversarial review returned **REQUEST CHANGES** on exact head
  `8b23e1a7bf9ee107693b13cd5b2e2a7df7a1f81b`, tree
  `312392f59558f9307f3394cde5f1c853d6b609ce`. The blocker was confined to
  semantic-signature provenance: the previous test authority began from the
  consolidated current schema and surgically removed terminal structures.
  That synthetic history retained dropped-column `attnum` holes and also
  reconstructed the two pre-007 price views with an `o.active` condition not
  present in the genuine historical schema. The rejected pre/post hashes are
  no longer authority.
- Corrective implementation commit
  `fa8f07d0860889250270f6aeb23813cf9d9ed231` replaces that source with the
  self-contained byte-exact fixture
  `procurement/tests/fixtures/schema_postgres_pre_terminal_198b213e.sql`.
  Its authority is commit
  `198b213e9b8f733e4cc76e568e91697d187e817f` (the sole parent of terminal
  implementation `326ad7659f41e63c9353e9372e7f67b94af47357`), Git blob
  `4f7dc2517f373513f132e1bf40970986bc607e55`, 22,818 raw bytes, and raw
  SHA-256
  `d5b5731d668d71a88af35e14ebe1fec60901f4bc222374303f7365d629dd38e6`.
  Tests reproduce the blob ID locally from the frozen bytes, so shallow CI
  needs neither repository history nor network access.
- Current migrations 001-006 were independently compared with the same files
  at `198b213...`, terminal commit `326ad765...`, and reviewed head
  `8b23e1a...`; they are byte-identical across that authority range. Frozen
  Git-blob / raw-SHA-256 pairs are: 001 `1ef0e23d...` /
  `66bc873f91142e0941728af4260031a908195195a2e8d1a54d4ed5fee28ff50b`;
  002 `bf4fed48...` /
  `950e9520a12938ca0bee68ac3d68976da5a6119ec97753d4a4c243cb80ea3ad9`;
  003 `fa7d1b3c...` /
  `079396b466baadea0501fd591aaa585a39299f6649bbc71fc52897d9d8a65e42`;
  004 `483332d9...` /
  `bb490864a7657da672505d3fcba9df8c87ded72fefa0497db11298a058b64e7e`;
  005 `b814439b...` /
  `c9cc337fe34857368c471f493702fa0b42691ac48fe3fae4ca1a4fc3ea929b01`;
  and 006 `7a331ae2...` /
  `3ea0e2f280395c83d99d51617c7ffc6d6c1097d95f90e1bcad59698e67d775b1`.
  Current migration 007 remains unchanged at blob `19af2602...`, raw SHA-256
  `657b4db6f150b26aa93a83ba32e1e8d648ed183d9c939f4ebd1109f6afcdd363`.
- Signature contract v2 starts with the exact historical fixture, reapplies
  the exact current 001-006 bytes in canonical order, computes PRE-007, then
  applies the exact committed 007 and computes POST-007. Protected columns on
  the three pre-existing relations (`variants`, review decisions, exclusions)
  retain relation/name/type/typmod/nullability/collation/identity/generated/
  storage/compression/default semantics but omit physical `attnum` and sort by
  relation/name. Ordered view output and the wholly migration-created authority
  table retain their column positions as material contract. Function, trigger,
  constraint, view, and authority-relation semantics are otherwise unchanged.
- Disposable PostgreSQL 16.9 generated the reviewed genuine-chain hashes:
  PRE-007
  `cf7e091c334c3a78e9ced12731025b2b7d08529cdf34e6cbe3818b85df36253a`;
  POST-007
  `26dac49f608dbc31527cc4fe105e854d3b6ab86ac1d094ce0508d1c4e0fbeced`.
  The post contract contains exactly 10 functions, 13 triggers, 20
  constraints, five views / 93 ordered view columns, one protected authority
  relation / 12 ordered authority columns, and 18 position-independent
  pre-existing protected columns.
- Two independently randomized genuine historical-chain schemas reproduce
  both frozen hashes. A separate regression creates real dropped-column holes
  on all three pre-existing relations, proves the protected raw `attnum` values
  differ after migration 007, and still reproduces byte-identical normalized
  protected-column payloads and the complete POST-007 hash. Source assertions
  prove neither current consolidated `schema_postgres.sql` nor hand-written
  DROP/recreated-view surgery participates in hash authority.
- Existing fail-closed semantic drift coverage remains green and now also
  includes a required-name extra function overload and a correct-table,
  same-name trigger redirected to a no-op function. Always-true helper,
  wrong-table trigger, tautological same-name constraint, superficially guarded
  `OR TRUE` view, UNLOGGED authority registry, and unexpected marker drift all
  continue to reject. Bootstrap isolation, downstream real-Git isolation,
  post-lock predecessor proofs, stale/concurrent execution, exact 858/0
  terminal mutation/replay, late-finalizer rollback, and State-E read-only
  replay remain unchanged and green.
- Deterministic validation passed: new G7 focus **7/7**; complete corrective
  module **58/58**; complete Phase 4 set **200/200**; Phase 5 **22/22**;
  startup hardening **10/10**; and authoritative suite **385/385**, with zero
  failures, errors, skips, expected failures, or unexpected successes. The
  module/global floors are now 58/385. The authoritative runner independently
  created and verified Python 3.13.11, PostgreSQL 16.9, loopback, and exact
  disposable database `procurement_test` before discovery. Every G7 database
  test used only the validated `TEST_DATABASE_URL` contract; ordinary
  `DATABASE_URL` was never fixture authority.
- Pinned `uv 0.12.3` and `uv lock --check`, Python compilation, `/bin/sh`
  bootstrap syntax, `git diff --check`, added-line credential-pattern review,
  and tracked generated-artifact/cache scan pass. The non-blocking review notes
  about newly named objects outside the frozen whitelist, independent Git-tool
  ownership re-attestation inside Python, and transaction-isolation readback
  remain recorded for later review; none is a demonstrated bypass and none was
  broadened into this G7 correction.
- Production database connections/writes: **0 / 0**. Shopify calls/writes:
  **0 / 0**. PO actions: **0**. No `neondb`, deployment, PR, merge, or Phase 6
  implementation occurred. Published-production corrective Phase 4 remains
  **OPEN**; Phase 6 remains owner-authorized but **PAUSED**.
- **Exact next action:** ChatGPT code re-review and independent adversarial
  re-review before PR, deployment, merge, or production execution.

### Prior final adversarial checkpoint — SUPERSEDED BY G7 PROVENANCE REMEDIATION

- ChatGPT approved design commit
  `e27e5d4644164161483dfd7ce15ff38c08a6aed6`. The implementation commits are
  `9699e677ba90e80cb0b2ade3ac5d10d17c676b4c` and
  `7c206eca74fe6a83c01bf1accd6f8192787e90bf`; the latter preserves the
  bootstrap's executable mode. The reviewed implementation tree before this
  documentation checkpoint is
  `3fcdc8ef565f40767aa3110254739d86cd7b6def` on
  `codex/phase4-published-production-reconciliation`.
- The Scheduled Deployment bootstrap is now POSIX `/bin/sh` and invokes every
  external utility through an absolute reviewed literal. It checks the fixed
  shell, ownership utility, temporary-directory utility, directory utility,
  cleanup utility, environment utility, Git, and noninteractive failure
  utility before use. Git receives an `env -i` allowlist with isolated
  `HOME`/`XDG_CONFIG_HOME`; clone, detached checkout, canonical origin, exact
  HEAD, exact tree, and clean status all precede repository Python.
- The sole permitted interpreter is the literal
  `/nix/store/yp3s28b4xjvcq53wapb1v7hv5hlmmmma-python-wrapped-0.1.0/bin/.python-wrapped`.
  There is no interpreter argument, environment override, `PATH` lookup,
  discovery, alternate, or fallback. `/nix`, `/nix/store`, the exact package
  directory, its `bin` directory, and the executable must all pass the
  reviewed non-writability/type/executability checks or the bootstrap stops
  before Python and before any database connection.
- Hostile-bootstrap tests placed fake `sh`, `bash`, `stat`, `mktemp`, `mkdir`,
  `rm`, `env`, `git`, `false`, and `python3` executables first in parent
  `PATH`, plus hostile Git hooks/templates/configuration. No sentinel ran. A
  real local clone completed every provenance proof, verified-clone Python
  received the exact synthetic authorized parent environment and parent
  `PATH` only after those proofs, and the ephemeral clone was removed through
  the trusted cleanup path. A separate writable-parent regression proves
  failure before Git or Python. GitHub CI portability is confined to a
  generated test-only copy using literal `/usr/bin/python3` when the approved
  Nix path is absent; the production bootstrap remains exact-Nix-only.
- Every canonical terminal Git derivation is now enclosed by the corrective
  sanitized subprocess environment: read-only classification, first terminal
  persistence, and mandatory replay. The real-Git integration regression
  changes only the terminal module's tracked repository anchor, delegates to
  the real canonical Git implementation, observes at least three real
  derivations with `PATH=/usr/bin:/bin` and disabled inherited configuration,
  proves the database URL and both review-token variables absent in every Git
  child, proves hostile Git/fsmonitor sentinels absent, and retains exact 858
  first-run / 0 replay mutation behavior.
- Canonical manifest and terminal persistence services gained only optional
  keyword-only `locked_precondition` callbacks. Defaults preserve all existing
  callers. Each callback runs immediately after the established advisory
  transaction lock and before canonical preflight/inspection or DML. The
  corrective caller re-proves exact A for manifest persistence, exact B for
  migration 007, exact C for terminal persistence, exact D/PRE_REBUILD for
  mandatory replay, and exact D/PRE_REBUILD for the real local finalizer.
- Two-connection PostgreSQL regressions prove stale A-to-B, B-to-C, C-to-D,
  and D-to-E classifications cannot repeat a committed stage. Additional
  post-classification drift tests cover unexpected migration markers at every
  mutating/replay entry point, pre-007 view drift at both A and B, duplicate
  Phase-4 alias provenance at B, and replay invoked directly at C or E. Every
  case rejects inside the lock-owning transaction and preserves the exact
  observed state; the stale D-to-E path never calls the finalizer twice.
- Migration 007 classification now attests a canonical PostgreSQL-catalog
  payload rather than object names alone. The payload signs 10 functions, 13
  triggers, 20 constraints, five operational views and their 93 output
  columns, 30 protected table columns, and the authority registry relation's
  table kind, persistence, RLS, replica identity, partition, and relation
  options. Target schema names are normalized, nested collections are sorted,
  canonical JSON is hashed, raw OIDs/timestamps/owners/statistics are excluded,
  and public read-only inspection retains the no-XID contract.
- **Superseded provenance:** independent review rejected the prior pre-007
  `ecf12c0...` and post-007 `238a8b88...` hashes because their fixture used
  consolidated-schema surgery rather than the historical authority chain. The
  G7 checkpoint above supplies the only current frozen hashes. Same-name
  always-true function, wrong-table trigger, tautological constraint,
  superficially guarded `OR TRUE` view, and UNLOGGED authority-table changes
  all classify `PARTIAL_OR_DRIFTED`; semantic drift blocks C, D, and E.
- The retained late-finalizer rollback regression invokes real
  `apply_rebuild_stage()` and the unmocked canonical
  `rerun_sales_identity_resolution()`, then raises only from
  `final_business_controls()` after real in-transaction finalization. At the
  injection point it observes 57,429 RESOLVED / 1,654 EXCLUDED,
  `sales_daily` 57,424 rows / 80,659.0000 units / $1,263,133.84,
  `canonical_aggregate_rebuilt=true`, `SALES_BACKFILL=PASS`, and
  `POST_REBUILD`. Fresh readback after rollback exactly equals pre-rebuild
  State D: 55,971 RESOLVED / 3,112 UNRESOLVED; 55,966 `sales_daily` rows /
  78,815.0000 units / $1,231,372.83; exact backfill/readiness rows and
  fingerprints; `SALES_BACKFILL=FAIL` with
  `MATERIAL_HISTORICAL_IDENTITIES_UNRESOLVED`; `CURRENT_TERMINAL_EXACT` /
  `PRE_REBUILD`; and zero POs/lines.
- Deterministic validation passed: corrective module **52/52**; complete Phase
  4 set **194/194**; Phase 5 **22/22**; startup hardening **10/10**; and the
  authoritative Procurement OS suite **379/379**, with zero failures, errors,
  skips, expected failures, or unexpected successes. The authoritative runner
  independently verified Python 3.13.11, PostgreSQL 16.9, loopback, and exact
  database `procurement_adversarial_test` before discovery. The corrective
  module/global floors rose from 36/363 to 52/379.
- Pinned `uv 0.12.3` reported the exact version and `uv lock --check` passed.
  Python compilation, `/bin/sh` syntax, `git diff --check`, changed-file
  credential-pattern inspection, sensitive-variable added-line review, and
  tracked generated-artifact/cache scan passed. Only explicit disposable
  loopback PostgreSQL 16 `_test` infrastructure was used; libpq redirect
  variables were cleared and connected database identity/major were verified
  before fixture DDL.
- Fail-closed deployment preflight observation: the approved interpreter is
  present and its exact package/bin/executable are non-writable in the current
  development image, but `/nix/store` itself is writable by this development
  user. The unmodified production bootstrap therefore correctly refuses to
  run here before clone/Python/database access. No weakening or interpreter
  substitution was made. The eventual Scheduled Deployment image must prove
  this exact interpreter and every reviewed non-writable parent check; if it
  does not, stop and return for a separately reviewed change. Also, the schema
  hash was generated on PostgreSQL 16.9 while published production was
  reported as 16.15; any minor-version deparser difference safely causes a
  pre-mutation false-fail and must not be bypassed.
- Future reviewed deployment command template (placeholders only):
  `/bin/sh ./scripts/phase4-published-production-bootstrap.sh '<REVIEWED_40_CHAR_SHA>' '<REVIEWED_40_CHAR_TREE>'`.
- Production database connections/writes during this remediation: **0 / 0**.
  Shopify calls/writes: **0 / 0**. PO actions: **0**. No deployment, PR,
  merge, or Phase 6 implementation occurred.
- Published-production corrective Phase 4 closeout remains **OPEN**. Phase 6
  remains owner-authorized but **PAUSED** behind it.
- **Exact next action:** ChatGPT code re-review and independent adversarial
  re-review before PR, deployment, merge, or production execution.

### Published-production environment correction — IMPLEMENTED / AWAITING INDEPENDENT REVIEW

- **Environment correction:** the prior Phase 4 closeout and Phase 5 live
  acceptance evidence labeled as production was obtained from Replit's
  development database, `heliumdb`. The published deployment uses a separate
  PostgreSQL database, `neondb`. This was an environment-identification error;
  independent read-only inspection found no evidence of rogue or partial
  mutation in `neondb`.
- Exact independently verified published-production prestate: database
  `neondb`; PostgreSQL 16.15; schema `public`; database-enforced read-only
  inspection; XID NULL; zero residual `phase5_ui_%` schemas; migrations through
  006 present; migration 007 wholly absent; 2,049 variants; 59,083 durable raw
  facts = 55,971 RESOLVED / 3,112 UNRESOLVED / 0 AMBIGUOUS / 0 EXCLUDED;
  55,966 `sales_daily` rows; zero review decisions; zero historical
  exclusions; zero approved Phase 4 old-ID alias families; zero purchase
  orders and zero PO lines.
- Exact published-production readiness prestate is
  `CATALOG_SYNC=PASS`, `SALES_BACKFILL=FAIL` with blocker
  `MATERIAL_HISTORICAL_IDENTITIES_UNRESOLVED`, `VENDOR_RULES=FAIL`, and the
  remaining four future gates WARN. PO generation remains disabled.
- Frozen `neondb` initial protected fingerprints are
  `sales_daily=fd2b4e504b492d9e7609ef8642320f7de300f5294369476da0877aee8da8b2e8`,
  `raw_resolution=06e2726cc33849fc180788fa036a45dcd1b1acd7af32cf813f0ec9311b7dd37a`,
  `sales_backfill_runs=d26f1326eea8e16be6626684db5623c291f582a63564e7aeda9c90167507d409`,
  `readiness_gates=3e3c67ec4fbf0f29824311b4b97ad77bc20635acc3a2e3822c89c73a3119c21a`,
  and the empty PO/PO-line digest
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Owner authorization is recorded for the corrective published-production
  reconciliation. Verified implementation baseline was exact `main`
  `631bd95e2680b1fcdba80a39f52669d83c8e93ac`, tree
  `2f9ed7a8e74967da7d5c48161cd3af1b8e557727`, on branch
  `codex/phase4-published-production-reconciliation`. Approved design
  checkpoint is `edec3ed8cbb75d1b926e31050e4770db4791a126`; implementation checkpoint is
  `e2a5dff9687ebac24a904f15e20b3d90b3f55ada`, tree
  `2bc62b20717c96933ca7287a01a56335fc131439`.
- The implementation adds a verified-clone Scheduled Deployment bootstrap and
  a narrow restart-safe corrective runner. Before any database connection the
  runner requires the deployment marker, database configuration, both
  non-empty review-token inputs, the existing constant-time authorization
  comparison, exact clean derived Git identity, exact reviewed commit/tree and
  canonical origin, and both frozen manifest hashes. The bootstrap executes no
  repository Python until a unique `/tmp` clone proves origin, detached HEAD,
  tree, and clean status; it has no packaged-source fallback.
- Every runner connection's first SQL statement proves exact database
  `neondb`, PostgreSQL major 16, schema `public`, and no assigned XID. The
  runner accepts only exact States A through E: frozen baseline; original
  manifest persisted/pre-007; post-007 `PRE_TERMINAL_EXACT`; current terminal/
  pre-rebuild; and current terminal/post-rebuild. Partial or mixed state stops.
  A completed State E invocation is a read-only no-op and does not call the
  finalizer or rewrite readiness.
- Existing Phase 4 services remain sole authority: original manifest dry-run
  and persistence, migration 007 plus its standard marker in one transaction,
  terminal dry-run/persistence/exact classification/Git provenance/advisory
  lock, mandatory zero-DML terminal replay, and
  `rerun_sales_identity_resolution()` for the fixed 2024-11-28 through
  2026-08-10 durable range. The corrective path has no Shopify client, sync,
  procurement, or PO action.
- ChatGPT's review of prior head
  `b744ea17b4ac0c6d32a718b6b4fe8385778fdc52` found no production-code defect
  and requested one additional Level-4 proof: rollback after the real
  canonical finalizer has changed State D but before the outer corrective
  transaction commits. The narrow remediation implementation checkpoint is
  `0d6ff674e64403d5840a3cb730f495e982f0b69f`, tree
  `d5e52b7648308e16c01997b9220c9fc565d1847c`. The regression
  `test_real_finalizer_changes_roll_back_when_final_controls_raise` patches
  only `final_business_controls()` to raise at that exact point; it does not
  mock `apply_rebuild_stage()`, `rerun_sales_identity_resolution()`, or the
  canonical finalizer. The corrective runner and bootstrap remain unchanged.
- The disposable rollback evidence run began and, after the injected failure,
  returned on a fresh connection to identical State-D fingerprints:
  `sales_daily=4d56a799ade44ee91e1119ccaad5be24abeec1ef273af6eb1fbe3662e32d3cc3`
  (55,966 rows),
  `raw_resolution=f79ead85ac0f5e828799b81b313f18f54273851822115b0aa302ea68fc37f8a5`
  (59,083),
  `sales_backfill_runs=7a11c470cfee5ba1b33aff1b678e2a68921be4f6193d08654a25810bb65d0629`
  (1), and
  `readiness_gates=a7d42841cf28ff56c4734d33541f75bd3479364c25d6ad8907fdb60f7755402d`
  (7); both PO fingerprints remained the empty digest. Before and after were
  exactly 55,971 RESOLVED / 3,112 UNRESOLVED / 0 AMBIGUOUS / 0 EXCLUDED;
  `sales_daily` 55,966 rows / 78,815.0000 units / $1,231,372.83;
  backfill status `COMPLETED` with `canonical_aggregate_rebuilt=false`;
  `SALES_BACKFILL=FAIL` with exact blocker
  `MATERIAL_HISTORICAL_IDENTITIES_UNRESOLVED`; terminal classification
  `CURRENT_TERMINAL_EXACT`; lifecycle `PRE_REBUILD`; zero terminal mutations;
  and zero POs/lines. Exact full backfill-run evidence and all exact readiness
  rows were included in the equality assertion, not merely these summaries.
- At the injected point, the unmocked real finalizer had visibly produced
  57,429 RESOLVED / 1,654 EXCLUDED / 0 unresolved / 0 ambiguous;
  `sales_daily` 57,424 rows / 80,659.0000 units / $1,263,133.84;
  `canonical_aggregate_rebuilt=true`; `SALES_BACKFILL=PASS` with zero blockers;
  terminal lifecycle `POST_REBUILD`; and changed fingerprints. Raising from
  the patched final validator then rolled all of those in-transaction effects
  back, proving the corrective wrapper remains the final commit boundary over
  the canonical finalizer's nested `conn.transaction()`.
- Independent adversarial review then returned **REQUEST CHANGES** at exact
  reviewed head `193ed4abcd699fe1c5dd44b679d509af5942a5c9`, tree
  `a5f24607c35cdcc161a17483a295a8cadf0335c8`, for two remaining fail-closed
  gaps: inherited Git configuration/environment could affect pre-verification
  Git children, and the state classifier accepted extra `migration:*`
  markers. The earlier late-finalizer rollback finding remains closed and its
  real-finalizer regression remains green.
- Remediation checkpoint `e620a5a353421aa67829ac24aee8362d650e5666`,
  tree `a829cbaac3c784fd94be40845434b2f2dec59283`, isolates every bootstrap Git
  operation with `/usr/bin/env -i`, fixed `/usr/bin/git` and
  `PATH=/usr/bin:/bin`, isolated mode-0700 `HOME`/`XDG_CONFIG_HOME`, disabled
  system/global Git configuration and prompts, and an explicit minimal
  allowlist. The corrective Python provenance section uses the same
  corrective-only isolation boundary around the unchanged canonical
  `derive_runtime_execution_git_identity()` path and restores the normal
  Python environment afterward. Database URLs, review tokens, inherited
  `GIT_*`, proxy, SSH/askpass, template, hook, and transport configuration are
  therefore unavailable to Git children.
- Real-Git regressions use local temporary repositories under hostile global
  and XDG configuration, `core.hooksPath`, an executable checkout hook, a
  hostile template hook, `GIT_CONFIG_*` injection, `core.fsmonitor`, a hostile
  leading `PATH` with a fake `git`, and synthetic database/token sentinels.
  Clone, checkout, and both bootstrap/Python provenance proofs succeeded via
  the fixed trusted Git binary; neither hook, fsmonitor, nor fake Git executed;
  a real Git child explicitly observed all three sensitive variables absent;
  and verified repository Python received the restored authorized parent
  environment only after all clone proofs.
- Migration state is now exact-dictionary classified: States A/B require only
  the seven named through-006 markers, each value exactly `applied`; States
  C/D/E require exactly those seven plus migration 007, again each exactly
  `applied`. Any missing, extra, or wrong-valued marker classifies as
  `PARTIAL_OR_DRIFTED`. A PostgreSQL regression traverses real A→B→C→D→E and,
  at every state, injects `migration:008_unapproved.sql` once with `applied`
  and once with `unexpected-value`; all ten cases stop through the real outer
  classifier before any permitted stage is called, then deterministically
  restore the exact lifecycle state.
- Dedicated corrective tests passed **36/36** against explicit disposable
  loopback PostgreSQL 16 `_test` infrastructure. Existing Phase 4 tests passed
  **142/142**, Phase 5 passed **22/22**, startup hardening passed **10/10**, and
  the authoritative full deterministic Procurement OS suite passed **363/363**
  with zero failures, errors, skips, expected failures, or unexpected
  successes. The full runner verified Python 3.13.11, PostgreSQL 16.9,
  `procurement_test`, and loopback before test discovery. Pinned `uv 0.12.3`
  lock validation, Python compilation, shell syntax, `git diff --check`, secret
  scan, and generated-artifact scan passed.
- Test fixtures use only the existing `TEST_DATABASE_URL` contract from
  `procurement/tools/run_tests.py`: PostgreSQL URL, loopback host, exactly one
  `_test` database name, no parameter/query/fragment tricks, cleared libpq
  `PG*` redirects, exact connected-database identity, and PostgreSQL major 16
  before fixture DDL. A production-style ordinary `DATABASE_URL` was present
  during focused corrective validation and was demonstrably ignored by the
  fixture path.
- Non-blocking residual risk: migration-COMPLETE verification still checks
  several schema protections primarily by object name rather than full
  semantic definition. No concrete same-named bypass was found. Scope remains
  bounded because clean B→C applies the exact reviewed migration SQL in one
  transaction, execution source is exact-SHA/tree/origin verified, and exact
  protected state/business controls remain mandatory. This residual is
  recorded for independent review and was not expanded into an unapproved
  schema-introspection redesign.
- Production database connections and writes during this implementation task:
  **0 / 0**. Shopify calls/writes: **0 / 0**. PO actions: **0**. No Scheduled
  Deployment was created and no PR was opened.
- Phase 4's implementation and owner-approved identity authority remain
  accepted, but published-production reconciliation is **IN PROGRESS** until
  independent implementation review, PR/CI, reviewed temporary Scheduled
  Deployment execution, and post-execution evidence are complete. Phase 6 is
  owner-authorized but **PAUSED** on this prerequisite.
- **Exact next action:** ChatGPT re-review and independent adversarial
  re-review before PR or any production connection/execution.

### Phase 5 Foundation UI — COMPLETE

- Formal acceptance result: **PASS**. The accepted implementation chain is
  design `7be544b8ccd89aba5fc78d74cf2d385f3e3753ef`, plan
  `31854acc7da591dcbf3422f3aff8bac51358d949`, UI implementation
  `1bb1cb5a1eb7b0daccf96cf67543fc32efcb256a`, and test-safety remediation
  `da6e45346b7960964db83a6362d05e47a6d6a66a`. PR #18, `Complete Phase 5
  Foundation UI acceptance remediation`, was reviewed at exact head
  `bfecaccfca2361d73078591e0d989921ec87446c` and merged as
  `2af6a7258695023ff7c24ad6ff3f1ad9de760d2d`, exact tree
  `c873c8097614babd14726eff182414fc38fb4e9a`.
- Exact-head Procurement CI run `33935952570` completed successfully on
  `bfecaccfca2361d73078591e0d989921ec87446c`. Post-merge Procurement CI run
  `33936303756` completed successfully on exact merged main SHA
  `2af6a7258695023ff7c24ad6ff3f1ad9de760d2d`. Dedicated Phase 5 tests passed
  22/22 and the complete deterministic Procurement OS suite passed 327/327
  with zero failures, errors, or skips.
- Independent live development acceptance ran against exact tree
  `c873c8097614babd14726eff182414fc38fb4e9a`. The required endpoints returned:
  `/procurement/admin/status` 200, `/procurement/reconciliation` 200,
  `/procurement/historical-sales/review` 200,
  `/procurement/data-sync-runs` 200, and `/procurement/health/full` 200. The
  temporarily started existing Procurement OS/API workflows were stopped
  immediately after acceptance.
- All four HTML surfaces—System Readiness, Catalog Reconciliation, Historical
  Sales Reconciliation, and Data/Sync Runs—displayed shared navigation to one
  another. `/data-sync-runs` remained GET-only and read-only, displayed
  authoritative catalog and historical-sales run evidence, including 59,083
  source facts / 57,429 resolved / 1,654 excluded / 0 unresolved / 0
  ambiguous, and exposed no sync, retry, rebuild, job, or mutation control.
- System Readiness displayed every canonical gate and exact message:
  `CATALOG_SYNC=PASS` — `Catalog reconciliation passed.`;
  `SALES_BACKFILL=PASS` — `Historical ShopifyQL sales backfill, identity
  accounting, and controls passed.`; `VENDOR_RULES=FAIL` — `Vendor operating
  rules are not yet confirmed complete.`; `INVENTORY_HISTORY=WARN` — `Own
  daily inventory snapshots are not yet confirmed running.`;
  `MAPPING_INTEGRITY=WARN` — `Supplier mapping integrity is not yet fully
  validated.`; `OPEN_PO_RECONCILIATION=WARN` — `Procurement PO reconciliation
  is not yet fully operational.`; and `PRICE_COVERAGE=WARN` — `Full-catalog
  verified supplier pricing is not yet complete.`
- PO generation visibly remained **DISABLED** for the exact canonical blocker
  `VENDOR_RULES`. The disabled control was inert and had no form, action,
  JavaScript, POST, or PO mutation path. Purchase orders remained 0 and
  purchase-order lines remained 0.
- Live GET-only no-write controls passed: readiness gates remained 7; the
  readiness fingerprint remained
  `66f69117e24adedf72b3a6df4fd80607482e8bb339c4803520e697237be10046`;
  gate statuses, messages, and `checked_at` values were unchanged; purchase
  orders and lines remained 0 before and after; and assigned transaction XID
  remained NULL. No acceptance GET caused database DML or readiness changes.
- The production-test incident remains disclosed: an earlier direct Phase 5
  integration-test invocation inherited production `DATABASE_URL`, created
  three isolated `phase5_ui_*` fixture schemas, and removed them in teardown.
  Independent read-only reconciliation subsequently proved zero residual
  `phase5_ui_%` schemas, all approved Phase 4 protected fingerprints exact,
  no public business-state drift, no PO creation, and unchanged protected
  source, resolution, readiness, and aggregate controls. Remediation
  `da6e45346b7960964db83a6362d05e47a6d6a66a` makes Phase 5 integration tests
  use only validated `TEST_DATABASE_URL`, requiring disposable loopback
  PostgreSQL 16 and exact `_test` database identity before fixture DDL. The
  remaining legacy direct-invocation test-harness pattern is deferred to Phase
  6; no Phase 6 implementation has started.
- `PHASE4_REVIEW_TOKEN_INPUT` was independently verified absent without
  accessing or exposing its value. `RECONCILIATION_REVIEW_TOKEN` remains
  separately governed. Phase 5 caused zero Shopify writes and added or invoked
  no PO-generation action.
- **Current boundary:** Phase 5 application/UI acceptance remains COMPLETE.
  Published-production Phase 4 correction now takes precedence. Phase 6 is
  owner-authorized but PAUSED until that prerequisite is independently
  reviewed, executed, and verified.

### Development-database Phase 4 closeout — COMPLETE HISTORICAL EVIDENCE ONLY

> Correction: this sequence ran against development `heliumdb`, not published
> production `neondb`. Its implementation/authority and deterministic outcomes
> remain valid, but its database results are not published-production closeout
> evidence.

- Owner-authorized closeout sequence executed from exact clean merged `main`
  SHA `dbd4cdc1d48e098e20e8f7642a64fb409966c793`, tree
  `fb9887834beff0b39a24f633503f3b78d8992f97`. Remote `origin/main`
  resolved to the same SHA. GitHub Procurement CI run `33818188106` was
  independently re-read through the GitHub API and was `completed / success`
  for that exact SHA.
- Before any production connection, both `PHASE4_REVIEW_TOKEN_INPUT` and
  `RECONCILIATION_REVIEW_TOKEN` were proven present and non-empty without
  printing, echoing, hashing, logging, or otherwise exposing either value. The
  existing `require_review_authorization` constant-time comparison passed.
- The development-database preflight used a database-enforced `REPEATABLE READ,
  READ ONLY` snapshot with no transaction ID before or after inspection. Runtime identity
  was PostgreSQL `16.10`, database `heliumdb`, schema `public`, and the database
  name matched the configured URL. Migration 007 was wholly absent. Frozen
  prestate was exact: 2,049 variants / 1,999 active / 46 retired-confirmed;
  59,083 raw facts = 55,971 RESOLVED / 3,112 UNRESOLVED / 0 AMBIGUOUS /
  0 EXCLUDED; 55,966 `sales_daily` rows; 343 review decisions; 8 active
  exclusions; 17 review aliases; 7 readiness gates with `CATALOG_SYNC=PASS`,
  `SALES_BACKFILL=FAIL`, and `VENDOR_RULES=FAIL`; 0 purchase orders and 0 PO
  lines.
- Exact protected prestate fingerprints were:
  `sales_daily=fd2b4e504b492d9e7609ef8642320f7de300f5294369476da0877aee8da8b2e8`
  (55,966 rows),
  `raw_resolution=06e2726cc33849fc180788fa036a45dcd1b1acd7af32cf813f0ec9311b7dd37a`
  (59,083),
  `sales_backfill_runs=d26f1326eea8e16be6626684db5623c291f582a63564e7aeda9c90167507d409`
  (1),
  `readiness_gates=3e3c67ec4fbf0f29824311b4b97ad77bc20635acc3a2e3822c89c73a3119c21a`
  (7), and the empty PO/PO-line digest
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- The legacy protected dry-run was also read-only/no-XID and proved
  `CURRENT_PROVENANCE=343`, `CONFLICT=0`, and zero planned mutations for the
  prior manifest state. It revalidated the original manifest SHA-256
  `95fe0c7902efc337bb51ba0b5a2f974f9b2ac76d7221a25e7dcd52a8cd28d287`.
- Only migration `procurement/db/007_phase4_terminal_disposition.sql` and its
  standard migration marker were applied, transactionally. Fresh read-only
  postconditions proved all 7 new variant columns, all 3 validated identity
  constraints, all 13 Phase 4 triggers, all 5 filtered operational views,
  2,049/2,049 pre-existing variants still `CURRENT`, zero premature
  historical-only rows, zero premature terminal provenance, and unchanged
  protected fingerprints.
- The protected terminal dry-run revalidated terminal manifest SHA-256
  `fb1e15e67fe66c7742b84ea2c50bf01ce8a5008f00b4887293404ac09d3f59ff`
  and classified the entire database `PRE_TERMINAL_EXACT` with no diagnostics,
  read-only/no-XID, and zero DML. Its exact plan was 43 restored identities,
  280 terminal decision supersessions, 8 original-exclusion normalizations,
  39 new proven alias families, 198 structured active exclusions, and 1
  authority registration.
- One serializable transaction changed `PRE_TERMINAL_EXACT` to
  `CURRENT_TERMINAL_EXACT` and committed exactly 858 controlled mutations.
  Fresh readback proved 43 RESTORE / 102 MAP / 198 EXCLUDE / 0
  LEAVE_UNRESOLVED; 43 exact inactive `HISTORICAL_ONLY` identities; 56 total
  approved source-ID alias families; 198 structured active exclusions; all
  current-state components true; no diagnostic; and no protected
  source/aggregate/gate/PO fingerprint change during terminal persistence.
- A fresh read-only terminal dry-run again returned
  `CURRENT_TERMINAL_EXACT`, zero DML, and no transaction ID. The mandatory
  second identical persistence execution returned
  `CURRENT_TERMINAL_EXACT -> CURRENT_TERMINAL_EXACT`, every planned mutation
  count zero, committed mutations zero, and identical before/after protected
  fingerprints.
- The public canonical `finalize_sales_backfill` path then re-resolved all
  59,083 durable facts, rebuilt the canonical aggregate, derived exclusion
  integrity from authoritative PostgreSQL state, and evaluated readiness. It
  completed with `status=PASS`, `run_status=COMPLETED`, zero blockers, 21/21
  chunks, 70/70 pages, durable source facts, zero duplicate observations,
  reconciled source/resolution/canonical controls, and
  `canonical_aggregate_rebuilt=true`.
- Final whole-source controls are exact: 59,083 facts = 57,429 RESOLVED /
  1,654 EXCLUDED / 0 UNRESOLVED / 0 AMBIGUOUS. Source totals are 82,501.0000
  net / 82,545.0000 absolute units and $1,300,975.14 net / $1,304,920.80
  absolute sales. Resolved totals are 80,659.0000 net / 80,693.0000 absolute
  units and $1,263,133.84 net / $1,264,065.52 absolute sales. Excluded totals
  are 1,842.0000 net / 1,852.0000 absolute units and $37,841.30 net /
  $40,855.28 absolute sales. `sales_daily` is exactly 57,424 rows /
  80,659.0000 units / $1,263,133.84 sales.
- Final resolution-method counts are exact: 36,397
  `EXACT_ACTIVE_VARIANT_ID`; 19,430 `APPROVED_VARIANT_ID_ALIAS`; 136
  `APPROVED_HISTORICAL_IDENTITY`; 443
  `EXACT_PRESERVED_HISTORICAL_VARIANT_ID`; 1,023
  `APPROVED_SOURCE_IDENTITY_DECISION`; 189 `EXPLICIT_EXCLUSION`; and 1,465
  `EXPLICIT_UNATTRIBUTABLE_EXCLUSION`.
- Authoritative exclusion integrity is `PASS` with no diagnostics, 198 exact
  active source keys, and 1,654 excluded facts. The original-eight bucket is
  8 keys / 189 rows / 44.0000 net and absolute units / $145.93 net and
  $169.91 absolute sales. The exhaustively-unattributable bucket is 190 keys /
  1,465 rows / 1,798.0000 net and 1,808.0000 absolute units / $37,695.37 net
  and $40,685.37 absolute sales.
- Fresh post-rebuild read-only verification classified the database
  `CURRENT_TERMINAL_EXACT` with lifecycle `POST_REBUILD`, zero planned
  terminal mutations, zero DML, and no transaction ID. Final protected
  fingerprints are:
  `sales_daily=43a6e808c5ff78d6de3cb2c7f382643f82935dc7d4f41d2fbaf72f9d995d4b14`
  (57,424),
  `raw_resolution=80ee8c2502eac33c75722d680f8e0ec5e0336ea08b72f341019f8d6b8e7e9b1f`
  (59,083),
  `sales_backfill_runs=f6789dfd2a064a62dcdbccc62ea21e5930080f29f47a879d333ce96073a2734b`
  (1), and
  `readiness_gates=66f69117e24adedf72b3a6df4fd80607482e8bb339c4803520e697237be10046`
  (7); both PO digests remain the empty-state digest.
- `SALES_BACKFILL` reached `PASS` through the canonical readiness path at
  `2026-09-04T11:48:28.619695Z`; its persisted evidence contains zero blockers
  and database-derived exclusion integrity `passed=true`. `CATALOG_SYNC`
  remains `PASS`; `VENDOR_RULES` remains `FAIL`; other not-yet-started gates
  remain `WARN`. Purchase orders and PO lines remain zero.
- Post-production machine validation passed 305/305 with zero failures,
  errors, skips, expected failures, or unexpected successes on Python 3.13.11
  and disposable loopback PostgreSQL 16.9. No production database was exposed
  to the test runner.
- Shopify access/writes, Packet A, Vendor Rules, forecasting,
  recommendations, procurement, PO generation/release, and deployments were
  all zero/not started. Phase 4 is complete. No downstream phase or workstream
  is authorized by this closeout.

### Historical checkpoint — Phase 4 owner-approved terminal disposition artifact freeze

- Owner authorization dated 2026-08-21 approved the terminal exclusion semantic
  `HISTORICAL_IDENTITY_UNATTRIBUTABLE_AFTER_EXHAUSTIVE_REVIEW`, all 19
  predecessor/successor continuity pairs, the final five individual MAP
  exceptions, and terminal exclusion of the three High Noon Tequila keys,
  KILLR flavor ambiguity, and both contradictory Popov size keys. Fiesta target
  `41193000796235` remains prohibited, and neither Popov size is canonical.
- The original 343-row manifest remains immutable historical authority at
  SHA-256 `95fe0c7902efc337bb51ba0b5a2f974f9b2ac76d7221a25e7dcd52a8cd28d287`.
  Its 280 effective `LEAVE_UNRESOLVED` decisions have not been changed in
  production. The append-only terminal supplement is
  `procurement/review/phase4_terminal_disposition_manifest.csv`, SHA-256
  `fb1e15e67fe66c7742b84ea2c50bf01ce8a5008f00b4887293404ac09d3f59ff`.
- The supplement is exactly 280 unique prior-LEAVE keys: 43
  `RESTORE_HISTORICAL_IDENTITY`, 47 `MAP_TO_CANONICAL`, 190
  `EXCLUDE_UNATTRIBUTABLE`, and 0 unresolved. RESTORE covers 435 raw rows,
  511.0000 net/absolute units and $8,506.52 net/absolute sales. MAP covers 200
  raw rows, 232.0000 net/absolute units and $4,096.03 net/absolute sales.
  Terminal unattributable exclusion covers 1,465 raw rows, 1,798.0000 net /
  1,808.0000 absolute units and $37,695.37 net / $40,685.37 absolute sales.
- Combined effective terminal intent across 343 source keys is 102 MAP, 198
  EXCLUDE (the immutable original exact eight plus 190 new terminal
  exclusions), 43 RESTORE and 0 LEAVE_UNRESOLVED. The 102 MAP keys cover 1,023
  raw rows and 96 distinct targets. Canonically sorted target-flow control
  SHA-256 is `5d6832cea3df7a4f45d31d7e7a8100409ddc078936095fe3c775ce862a1f64a6`.
  The 43 RESTORE keys use 43 distinct exact historical Variant IDs; each target
  equals its source historical Variant ID. All 19 continuity successors are
  restored and all 19 predecessors map to the corresponding successor.
- The original 3,112 unresolved raw facts terminally partition into 1,458
  resolved-attribution rows and 1,654 excluded rows: resolved-attribution
  impact is 1,844.0000 net/absolute units and $31,761.01 net/absolute sales;
  exclusion impact is 1,842.0000 net / 1,852.0000 absolute units and
  $37,841.30 net / $40,855.28 absolute sales.
- Eventual post-rebuild whole-source controls are frozen at 59,083 facts:
  57,429 RESOLVED, 1,654 EXCLUDED, 0 UNRESOLVED and 0 AMBIGUOUS; 80,659.0000
  resolved net / 80,693.0000 absolute units; 1,842.0000 excluded net /
  1,852.0000 absolute units; $1,263,133.84 resolved net / $1,264,065.52
  absolute sales; and $37,841.30 excluded net / $40,855.28 absolute sales.
  Source totals remain 82,501.0000 net / 82,545.0000 absolute units and
  $1,300,975.14 net / $1,304,920.80 absolute sales. Expected `sales_daily` is
  57,424 rows, 80,659.0000 units and $1,263,133.84 sales.
- Frozen resolution-method counts are: 36,397 `EXACT_ACTIVE_VARIANT_ID`;
  19,430 `APPROVED_VARIANT_ID_ALIAS`; 136
  `APPROVED_HISTORICAL_IDENTITY`; 443
  `EXACT_PRESERVED_HISTORICAL_VARIANT_ID`; 1,023
  `APPROVED_SOURCE_IDENTITY_DECISION`; 189 `EXPLICIT_EXCLUSION`; and 1,465
  `EXPLICIT_UNATTRIBUTABLE_EXCLUSION`.
- Final exclusion reason buckets are separately controlled: the original exact
  eight use `PHASE4_ORIGINAL_EXACT_NON_PRODUCT_EXCLUSION` and cover 189 raw
  rows, 44.0000 net/absolute units and $145.93 net / $169.91 absolute sales;
  the new 190 use
  `HISTORICAL_IDENTITY_UNATTRIBUTABLE_AFTER_EXHAUSTIVE_REVIEW` and cover the
  1,465-row controls above. An `EXCLUDED` status alone is never readiness
  evidence: later implementation must prove effective owner-approved ledger
  decisions, allowlisted reasons, exact source scope, manifest/evidence
  provenance, no target, complete membership and exact reason-coded financial
  reconciliation.
- Canonical authority and governance text now record the approved semantic.
  Runtime code, SQL/schema, `rules.toml`, database state, catalog, aliases,
  source facts, aggregate sales, readiness gates, Shopify and POs remain
  unchanged. Phase 4 is not complete.

### Historical checkpoint — Phase 4 controlled identity-decision persistence

- The independently reviewed, owner-approved 343-row manifest was persisted
  exactly once to production under the one-time sequencing exception. Manifest
  SHA-256: `95fe0c7902efc337bb51ba0b5a2f974f9b2ac76d7221a25e7dcd52a8cd28d287`;
  production run: `d389079c-eabf-49b5-a245-40a207025fd7`.
- Execution branch: `phase4/identity-decision-persistence`; approved design and
  plan commit: `8d3dc3c5aedcf331880c7af303706f8d08176439`; implementation commit:
  `ed13b3aba73be86e8c7df0db4874fa3445710a43`; validator-remediation and exact
  executing commit: `30b6d81d2b53ad66200d4821255597e3766d72f7`.
- PR #13, `Phase 4 controlled identity-decision persistence`, is **MERGED**.
  The independently reviewed final head was
  `28370f6176c235391a5682146703326af6f7a96f`; the normal merge commit and
  current `main` checkpoint is
  `4d0c12fec29780214b944c6d625faec5cc8a30c5`.
- Independent review of the corrected identity manifest returned **APPROVE**.
  The full persistence implementation/result review returned **APPROVE WITH
  NON-BLOCKING FINDINGS**. Its sole LOW finding was remediated by deriving the
  effective-decision conflict count from the deterministic latest ledger state;
  the targeted delta review returned **APPROVE** with no blocking or
  non-blocking findings.
- Final machine validation passed **243/243**. Exact-head Procurement CI run
  `32435931948` completed **SUCCESS** on reviewed head
  `28370f6176c235391a5682146703326af6f7a96f`; post-merge Procurement CI run
  `32436953358` completed **SUCCESS** on merge/main SHA
  `4d0c12fec29780214b944c6d625faec5cc8a30c5`. The Bushmills regression accepts
  only representations that recompute to the same canonical
  `HistoricalIdentityIndex.source_key`; genuine title, SKU, variant/size, and
  old-Variant-ID changes remain hard stops.
- The final pre-apply dry-run was database-enforced read-only with no assigned
  transaction ID. Controls were exact: 343 unique keys; 341 material and 2
  nonmaterial; 3,112 affected raw rows; 55 MAP, 8 EXCLUDE, and 280
  LEAVE_UNRESOLVED; `MISSING=343`, `LEGACY_COMPATIBLE=0`,
  `CURRENT_PROVENANCE=0`, and `CONFLICT=0`; `SALES_BACKFILL=FAIL`.
- The one serializable production transaction inserted 343 provenanced ledger
  decisions, 8 active exclusions, 17 safe uniform old-ID alias families, and
  343 decision change-log rows. It normalized zero legacy decisions and
  committed 711 total controlled mutations. The transaction's complete
  readback and protected-state assertions passed before commit.
- Fresh-connection read-only reconciliation proved 343/343 effective source
  keys with current manifest provenance: 55 MAP, 8 EXCLUDE, and 280
  LEAVE_UNRESOLVED; all 55 MAP targets populated; 51 distinct targets; zero
  missing targets or conflicting effective decisions; NUTRL Fruit 3/3 maps to
  `41716813627467`; Fiesta target `41193000796235` has zero mappings; and High
  Noon Tequila Variety remains 3/3 LEAVE_UNRESOLVED.
- The active exclusion set is exactly:
  `0||DELIVERY FEE|`; `0||SHIPPING FEES|`; `0||TIP|`; `||TIP|`;
  `0||BUFFALO HOUSE GIFT CARD|BUFFALO HOUSE GIFT CARD`;
  `||BUFFALO HOUSE GIFT CARD|BUFFALO HOUSE GIFT CARD`;
  `41173357133899||BUFFALO HOUSE GIFT CARD|10.00`; and `|||`.
- Protected state was byte-for-byte unchanged before and after persistence:
  `sales_daily` 55,966 rows / `fd2b4e504b492d9e7609ef8642320f7de300f5294369476da0877aee8da8b2e8`;
  raw resolution 59,083 / `06e2726cc33849fc180788fa036a45dcd1b1acd7af32cf813f0ec9311b7dd37a`;
  sales-backfill runs 1 / `d26f1326eea8e16be6626684db5623c291f582a63564e7aeda9c90167507d409`;
  readiness gates 7 / `3e3c67ec4fbf0f29824311b4b97ad77bc20635acc3a2e3822c89c73a3119c21a`;
  purchase orders 0 and lines 0, each with the empty-state SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- The mandatory second dry-run was read-only/no-XID and a true no-op:
  `CURRENT_PROVENANCE=343`; `MISSING=0`; `LEGACY_COMPATIBLE=0`; `CONFLICT=0`;
  decision, exclusion, alias, audit, normalization, and total planned mutations
  all equal zero.
- Historical-sales rebuild/re-resolution was not run. `SALES_BACKFILL` was not
  reevaluated or changed and remains **FAIL**. No readiness gate, Shopify data,
  Vendor Rules, forecasting/procurement data, historical aggregate, raw
  resolution, purchase order, or PO line was changed. Purchase orders remain
  **0** and purchase-order lines remain **0**.

### Repository and tests

- Verified authorized `origin/main` baseline for the terminal artifact freeze:
  `97fe3868fa87d17d1a8f236d993c35cd8db83805`.
- Phase 4 starting HEAD: `90a6b9ec2469d541ff11cb3716807754fd4edb05` (`Add durable Codex and Claude project handoff`). Verified Phase 4 implementation checkpoint: `a78b5808551f3bae584367a631cf25776d3ff038` (`Phase 4 historical sales backfill and reconciliation workflow`).
- Authoritative current test command, run from the repository root:
  `./scripts/procurement-tests`.
- Historical Phase 4 evidence only: the **142/142 PASS** checkpoint used
  `cd procurement && PYTHONPATH=src python3 -m unittest discover -s tests -v`,
  with 0 failures, 0 errors, 0 skips; unittest time 2.410 seconds and measured
  wall time 3.181 seconds on 2026-08-10. That direct unittest command is
  superseded and must not be used for current validation.
- Coverage includes an isolated, fully rolled-back PostgreSQL integration workflow for raw page persistence, interruption durability, mapping/exclusion audit, local aggregate rebuild, restatement, idempotent rerun, durable range resume, conflicting-alias rollback, and independent review of multiple zero-ID identity groups.

### PR #11 deployment reconciliation/hardening closeout — MERGED / DEPLOYED / CLOSED

- Reviewed head:
  `bfbe908189b35a64e6fef91b1839782ded3450b4`; merge SHA:
  `ae902a57ec22ad7f6911a57278f8997de3d0cdd5`; release tree:
  `3bd9063502f782ebd93c3a4ed65130b73220ad62`.
- Pre-merge Procurement CI run #17 (`32252622709`) completed `SUCCESS` with
  **10/10** deterministic deployment-startup tests and **199/199** Procurement
  OS tests. Post-merge Procurement CI run #18 (`32254371003`) also completed
  `SUCCESS`.
- Independent Replit platform review initially returned `BLOCK` on unproven
  startup timing. Exact-head isolated DELTA testing then returned `APPROVE`:
  supervisor launch to Node `/api/healthz` 200 was **713 ms** and **1,483 ms**;
  SIGTERM cleanup was **388 ms**; forced post-readiness FastAPI death failed
  closed and removed Node health within **493 ms**.
- Workspace reconciliation preserved
  `backup/pre-reconcile-production-startup-hardening` at
  `f4a57e57f7fdcdd74225703be6dbb96aff6f2e23`, then reconciled to the exact merge
  tree with a clean working tree. Local validation passed the same **10/10**
  startup tests, the complete **199/199** Procurement suite against a disposable
  loopback PostgreSQL database, and GET-only FastAPI, Node, and
  Node-to-FastAPI health smokes.
- Replit deployment `abcc03bd-9cd4-47fa-8f3e-9b198156c4f9` published
  successfully. Publish checkpoint
  `4bde08152cf958dc97686e01a4f27d83fdb4961f` has the identical release tree and
  is preserved at `backup/post-publish-checkpoint-4bde0815`.
- Fresh production logs proved fail-closed order: the Python supervisor launched
  FastAPI, loopback `GET /health` returned 200, the supervisor logged
  `FastAPI procurement backend is healthy; starting Node API service`, Node
  listened on 8080, and Replit received `/api/healthz` 200. After readiness
  there were no 500/502 responses, connection-refused errors, timeouts, crashes,
  or restarts.
- Direct unauthenticated production checks remained correctly access-limited:
  `/api/healthz` and `/procurement/health` returned 307 to the private Replit
  shield, and no authenticated bypass mechanism was available or attempted.
- Read-only development/production verification found identical schemas and
  application-relation counts, including `variants=2049`, `prices=271`,
  `sales_daily=55966`, `source_facts=59083`, `readiness_gates=7`,
  `purchase_orders=0`, and `purchase_order_lines=0`. Gates were unchanged:
  `CATALOG_SYNC=PASS`, `SALES_BACKFILL=FAIL`, and `VENDOR_RULES=FAIL`.
- This milestone made no identity decision, mapping, exclusion, historical
  rebuild, readiness change, Shopify write, or PO action.
  `procurement/docs/PHASE_STATUS.md` is intentionally unchanged because no
  official phase or program milestone changed.

### Phase 4 historical-review catalog search implementation checkpoint

- Objective: add a small, read-only local catalog search/picker to the existing
  historical-sales human-review page. Search and selection provide evidence and
  populate the existing Canonical Variant ID field; they never decide identity
  or submit the protected mapping form.
- Exact base: `6a833f8318549aaf4b62ff400168b306579b90c6`.
- Branch: `phase4/historical-review-catalog-search`.
- Approved design commit:
  `b9bcf92849bbbad67e1b9fedb229b9b693cae856` (`Design Phase 4 historical
  catalog search helper`).
- Exact implementation/test commit:
  `746b292820b0a77be2fcb6d5933d45e35898cfcd` (`Add Phase 4 historical catalog
  search picker`).
- Implementation: `search_historical_sales_catalog` performs one bounded,
  parameterized local PostgreSQL `SELECT` over stored Variant ID, SKU, barcode,
  product title, variant title, and handle evidence. Query length is limited to
  128 characters, results are capped at 20, SQL wildcard characters remain
  literal, and relevance plus Variant ID provide deterministic order. The
  read-only endpoint is `GET /historical-sales/review/catalog-search?q=...`.
- Target eligibility remains the existing exact-`variants`-membership contract.
  Search exposes `active` and `catalog_state` as evidence and does not invent an
  active-only rule; preserved inactive historical variants remain legitimate
  canonical owners under `HistoricalIdentityIndex`. The permanent mapping path
  already rejects unknown targets and transactionally verifies that the resolver
  reaches the exact requested canonical Variant ID. No mapping-validation defect
  requiring a change was found.
- UI: each unresolved review card has an isolated vanilla-JavaScript picker.
  Results use neutral labels and DOM `textContent`; explicit selection copies the
  exact result ID only into that card's existing mapping field. It does not submit
  a form, call the decision service, create an alias/exclusion, rebuild sales,
  change readiness, or call Shopify. Existing deterministic candidates, source
  evidence, conflicts, materiality, sales impact, reviewer, reason, and review
  token controls remain visible and separate.
- Deterministic result: **198 discovered / 198 executed / 198 passed**, with 0
  failures, 0 errors, 0 skips, 0 expected failures, and 0 unexpected successes.
  Coverage includes literal wildcard/quote/injection probes, every stored search
  field, empty/long/no-result input, result cap/order, inactive-status evidence,
  generic error rendering, exact/card-local selection, no decision or Shopify
  path, and a disposable-PostgreSQL business-state hash proving no search writes.
- Pinned `uv 0.12.3` lock validation passed after resolving 22 packages. Python
  compilation passed for `main.py`, `procurement/src`, `procurement/tools`, and
  `procurement/tests`. `git diff --check`, changed-file secret safety, tracked
  auth/generated-artifact safety, and `origin/main` scope checks passed.
- Exact changed files at this checkpoint:
  `docs/CODEX_HANDOFF.md`,
  `docs/superpowers/specs/2026-08-16-historical-review-catalog-search-design.md`,
  `procurement/src/procurement_os/api.py`,
  `procurement/src/procurement_os/sales.py`,
  `procurement/tests/test_historical_sales_review_api.py`, and
  `procurement/tests/test_phase4_postgres_integration.py`.
- No migration or dependency change was made. Production database access = 0;
  Shopify access = 0; Shopify writes = 0; identity decisions = 0; mappings = 0;
  exclusions = 0; rebuilds = 0; readiness changes = 0; deployments = 0; PO
  actions = 0. `SALES_BACKFILL` remains **FAIL** and all 343 grouped identities
  remain pending human review. `procurement/docs/PHASE_STATUS.md` is unchanged.
- This pre-review implementation boundary is superseded by the completed review,
  owner-authorized PR #9 merge, and post-merge closeout recorded below.

### Phase 4 catalog-search independent-review remediation checkpoint

- Claude independently reviewed exact prior branch head
  `87d347a4efee7e420c2c302de8e34bb09bfd7fe9`, reproduced the complete
  **198/198 PASS** result, and returned **APPROVE** with four LOW findings.
- Owner-authorized narrow remediation accepted only LOW-1 and LOW-4. Exact
  remediation commit before this handoff-only update:
  `59cea38575da99c1c0829a4063273d7db03a983c` (`Harden Phase 4 catalog search
  review tests`). No runtime or business-rule file changed.
- LOW-1 remediated: `REQUIRED_MODULE_MINIMUMS` now matches the final discovered
  counts for `test_historical_sales_review_api.py` (**16**) and
  `test_phase4_postgres_integration.py` (**6**). Their prior floors were 12 and
  4. `GLOBAL_MINIMUM_TESTS` remains derived from the module sum and is now 199.
  An explicit discovery audit proved that deleting any one test from either
  module now violates its required floor.
- LOW-4 remediated with
  `test_unknown_mapping_target_is_rejected_without_partial_persistence`, using
  disposable PostgreSQL and the real
  `record_historical_sales_review_decision`. A nonexistent canonical Variant ID
  raised the exact safe `ValueError` `unknown canonical Variant ID`. Before and
  after values matched for alias, review-decision, change-log, exclusion, and
  unknown-variant counts; the complete `SALES_BACKFILL` readiness row; sales
  aggregates; run state; and the broader business-state hash. No partial write
  occurred, and the existing runtime guard required no change.
- Final deterministic totals: **199 discovered / 199 executed / 199 passed**,
  with 0 failures, 0 errors, 0 skips, 0 expected failures, and 0 unexpected
  successes. Exact final module counts are 16 API-review tests and 6 Phase 4
  PostgreSQL integration tests.
- LOW-2 (weak source-inspection test) and LOW-3 (`business_state_hash` omits
  some run-detail tables) are explicitly deferred as non-blocking test hygiene.
  Independent-review NOTE-1 (unauthenticated read-only catalog exposure),
  NOTE-2 (ordering case asymmetry), and NOTE-3 (prefix-tier writer-test
  coverage) remain accepted observations and were not changed in this narrow
  pass.
- Production database access = 0; Shopify access = 0; identity decisions = 0;
  rebuilds = 0; readiness changes = 0; deployments = 0; PO actions = 0. Phase 4
  remains incomplete, `SALES_BACKFILL` remains **FAIL**, all 343 unresolved
  groups remain untouched, and `procurement/docs/PHASE_STATUS.md` is unchanged.
- This remediation-review boundary is superseded by Claude's DELTA approval,
  ChatGPT business-rule approval, owner merge authorization, and the merged PR #9
  checkpoint below.

### PR #9 post-merge G12 closeout — MERGED / CLOSED

- PR #9, `Phase 4: add local catalog search to historical-sales review`, is
  **MERGED / CLOSED**. The exact reviewed PR head was
  `e597ae5a787e7ec24ea81d82285281da09f770e5`; the exact owner-authorized merge
  commit now on `origin/main` is
  `323702d06c8ba96525e97f9bf94289a164615b73`.
- Pre-merge Procurement CI run #11 (`31967110216`) was **SUCCESS** for pull
  request head `e597ae5a787e7ec24ea81d82285281da09f770e5`. Post-merge Procurement CI run
  #12 (`31967543024`) was **SUCCESS** for pushed main head
  `323702d06c8ba96525e97f9bf94289a164615b73`.
- Final deterministic baseline is **199 discovered / 199 executed / 199 passed**,
  with 0 failures, 0 errors, 0 skips, 0 expected failures, and 0 unexpected
  successes.
- Review and authorization record: Claude broad adversarial review **APPROVE**;
  Claude DELTA review **APPROVE**; ChatGPT business-rule review **APPROVE**; the
  owner explicitly authorized the PR #9 merge.
- The merged helper searches only local PostgreSQL catalog evidence and is
  read-only. It makes no Shopify call, makes no automatic identity decision, and
  preserves the existing explicit human mapping controls and review-token
  protected decision path.
- Deferred non-blocking review hygiene remains: LOW-2, the weak
  source-inspection control; and LOW-3, incomplete table coverage in
  `business_state_hash`. Neither deferred item changes accepted runtime behavior
  or the merge disposition.
- This merge does not complete Phase 4. `SALES_BACKFILL` remains **FAIL**; 343
  grouped identities, including 341 material groups, remain pending human review.
  This milestone made no identity decision, ran no rebuild/re-resolution, changed
  no readiness gate, deployed nothing, and started no downstream phase or
  post-foundation workstream.
- `procurement/docs/PHASE_STATUS.md` remains unchanged because PR #9 did not close
  or materially change the canonical Phase 4 milestone.

### PR 4a deterministic CI/tooling closeout

- PR #5 / PR 4a is **MERGED / CLOSED**. The exact reviewed head was
  `c04b923f57f0c38411d4e6509163fd7734ef681d`; the owner-approved merge commit
  on `main` is `8d8a07a082a575ef35c6b37ecb6dedc7f47cbbaf`.
- Pre-merge GitHub Procurement CI run #3 was **SUCCESS** on the exact reviewed
  head `c04b923f57f0c38411d4e6509163fd7734ef681d`. Post-merge GitHub Procurement
  CI run #4 was **SUCCESS** on the exact `main` merge commit
  `8d8a07a082a575ef35c6b37ecb6dedc7f47cbbaf`.
- PR 4a and this documentation-only closeout do not complete or alter a
  procurement phase. Phase 4 remains incomplete.
- Baseline at `678a689`: **142/142 PASS**, 0 failures, 0 errors, 0 skips.
- Post-closeout regression evidence: the current complete deterministic suite is
  **160 discovered / 160 executed / 160 passed** on Python 3.13.11 and
  disposable local PostgreSQL 16.9, with 0 failures, 0 errors, 0 skips, 0
  expected failures, and 0 unexpected successes.
- Runner self-tests: **18/18 PASS**. They prove fail-closed handling for expected
  failures, unexpected successes, skips, missing required modules, deficient
  per-module counts, unregistered on-disk test modules, discovery/execution
  mismatch, non-loopback URLs, non-test database names, unsafe URL/libpq routing
  inputs, inherited runtime database isolation, connected-database mismatch, and
  PostgreSQL-major mismatch. The runner self-test module is itself registered at
  its 18-test minimum.
- CI parity is Python 3.13 only, uv 0.12.3, and the immutable PostgreSQL 16 image
  `postgres:16@sha256:95206741a5b214807675e14165369d05b93a9cf692223b616d07cca227e74b0b`.
  The image was independently pulled and reported PostgreSQL 16.14. `uv lock
  --check`, Python compilation, shell syntax, TOML parsing, YAML parsing/format,
  diff whitespace, changed-file secret safety, and origin/main scope checks pass.
- PR 4a scope proof: the branch changed only CI/tooling, runner self-tests, runtime and
  dependency metadata, Procurement test-command/setup documentation, and this
  handoff. There are zero changes under `procurement/src/`, `procurement/db/`,
  `procurement/config/`, or `procurement/docs/PHASE_STATUS.md`. There are zero
  procurement business-logic, API-behavior, migration, Shopify, F4, or PR 4b
  changes; no program/phase milestone changed.
- G12 closeout scope proof: only `docs/CODEX_HANDOFF.md` and `replit.md` change;
  `procurement/docs/PHASE_STATUS.md` remains unchanged.
- Non-blocking future tooling follow-up: the current test-module registration
  invariant assumes a flat `procurement/tests/test_*.py` layout. Nested test
  directories are not yet protected by that completeness invariant.
- The historical PR 4a authorization boundary is superseded by the merged PR 4b
  checkpoint and post-merge closeout below.

### PR 4b post-merge G12 closeout — MERGED / CLOSED

- PR #7 / PR 4b, `PR 4b: Harden authoritative catalog and scoped readiness`, is
  **MERGED / CLOSED**. The exact reviewed PR head was
  `302a14673ce01bf130f28f66743e74c935ae4a03`; the owner-authorized merge
  commit now on `origin/main` is
  `527498ce39dfa504c32916b16478cbe02dc6781c`.
- Pre-merge GitHub Procurement CI run `31925468640` was **SUCCESS** on the exact
  reviewed head. Post-merge GitHub Procurement CI run `31925753302` was
  **SUCCESS** on the exact merge commit.
- Final deterministic totals were **193 discovered / 193 executed / 193
  passed**, with 0 failures, 0 errors, 0 skips, 0 expected failures, and 0
  unexpected successes.
- Independent review disposition: Claude Code DELTA review **APPROVE**; Cursor
  targeted specialist review **APPROVE**; ChatGPT business-rule review
  **APPROVE**. The owner explicitly authorized the merge, and PR #7 merged
  successfully.
- This merge and documentation-only G12 closeout did not complete Phase 4.
  `SALES_BACKFILL` remains **FAIL**; all 343 unresolved historical identity
  groups, including 341 material groups, remain for authenticated human review.
- No deployment, Shopify access or write, catalog sync, PO generation or
  release, identity decision, or PR 4c work occurred as part of this closeout.
  `procurement/docs/PHASE_STATUS.md` remains unchanged because no official
  phase/program milestone changed.

### PR 4b authoritative catalog/readiness hardening implementation checkpoint

- Objective: F1 authoritative catalog-run semantics plus owner-approved F4
  scoped readiness semantics.
- Branch: `hardening/pr-4b-readiness-catalog`.
- Exact base: `d90f7313fc6048697ef74553c3895a88e9ac8a04`.
- Implementation commit:
  `fa848cde427b405838dc6401350487718671ffe4` (`Implement scope-aware readiness
  and catalog authority`).
- This implementation checkpoint is now contained in merged PR #7. The merge
  does not authorize deployment or PR 4c.
- F1 result: there is one authoritative newest-attempt catalog selector,
  ordered by `started_at DESC, catalog_sync_id DESC`. It never falls back to an
  older successful run; an incomplete or failed newest attempt fails closed;
  and `CATALOG_SYNC` can pass only when all implemented deterministic catalog
  controls pass.
- F4 result: `FAIL` blocks the affected/applicable scope; `WARN` remains
  non-blocking; missing applicable required evidence fails closed; unrelated
  vendor/variant failures do not create global blocks; exception scope matching
  is conjunctive; and existing global required failures still block.
- Exact completed G4 test totals:
  `discovered=186; executed=186; passed=186; failures=0; errors=0; skips=0;
  expectedFailures=0; unexpectedSuccesses=0`. All 19 registered test modules
  met their per-module minimums, with no missing or unregistered test module.
- Dependency control used the repository-persistent pinned executable, which
  reported `uv 0.12.3 (x86_64-unknown-linux-gnu)`; `uv lock --check` exited 0
  after resolving 22 packages.
- Python compilation passed for `main.py`, `procurement/src`,
  `procurement/tools`, and `procurement/tests`. Working-tree and
  base-to-implementation `git diff --check` controls passed. All 1,036 added
  lines passed the changed-file secret scan; no auth state was tracked; and no
  unintended cache, bytecode, log, temporary, build, dependency, or generated
  artifact was tracked.
- Required PR 4b A-Q adversarial coverage is complete and deterministic.
- Additional F4 guardrails passed: an existing global `VENDOR_RULES` `FAIL`
  still blocks; undeclared missing `VENDOR_RULES` is not a universal blocker;
  declared-applicable missing `VENDOR_RULES` fails closed; and all relevant
  status/API consumers use the same authoritative `catalog_sync_id`.
- G4 used only disposable loopback PostgreSQL test infrastructure. There was
  zero production database access or write and zero Shopify access or write.
  PR 4b made no migration, no identity decision, no PO generation or release,
  and no deployment.
- Phase 4 remains **INCOMPLETE**. The 343 historical identity decisions remain
  untouched, and `SALES_BACKFILL` remains operationally outstanding. No
  official phase/program milestone changed, and
  `procurement/docs/PHASE_STATUS.md` remains unchanged.

### PR 4b G7 review remediation checkpoint — MERGED / CLOSED

- Independent Claude review returned **REQUEST CHANGES** against exact reviewed
  head `d978ab17e601fdc317e8e0b7a5da34b26f03afcc`.
- Exact remediation implementation commit/head before this handoff-only update:
  `b30b2706fe065373e6ad6ec4d5dfda481678e3f3` (`Remediate PR 4b review
  findings`). Its parent is the exact reviewed head; no commit was amended or
  rebased.
- Accepted HIGH-1: Shopify `productVariantsCount` drift is a control statistic,
  not authoritative catalog data and not a `CATALOG_SYNC` blocker. Pagination
  plus the independent active-product `variantsCount` verification remains
  authoritative. Reported count, mismatch, and delta remain explicit diagnostic
  evidence; they do not produce `WARN` or block readiness. All other authorized
  deterministic catalog controls remain fail-closed.
- Accepted HIGH-2: the divergent latest-`COMPLETED` selectors were removed from
  `tools/run_identity_investigation.py` and
  `tools/diagnose_count_discrepancy.py`. Both now use the centralized newest-
  attempt evaluator. Missing, failed, running, or structurally incomplete newest
  attempts are refused without older-success fallback. A structurally complete
  run may still be investigated when unresolved catalog identities are its only
  readiness blocker. The selector-uniqueness guard now scans runtime/tooling
  Python across `procurement/`, excluding tests, with case/whitespace-tolerant
  SQL detection.
- MEDIUM-1 was rejected as a defect: owner-approved exception matching remains
  conjunctive. A combined vendor/variant exception does not block vendor-only
  scope; it blocks when both dimensions match; unrelated dimensions remain
  isolated. The caller contract now states that future final-PO logic must
  evaluate each applicable line with vendor and variant scope. No PO engine was
  added.
- MEDIUM-2 was preserved and documented: a run-scoped HIGH/CRITICAL exception
  blocks its matching run, not another run and not a global request without a
  run. A truly global HIGH/CRITICAL exception still blocks global status.
- Accepted MEDIUM-3: unsupported readiness `scope_type` values now raise a clear
  `ValueError` before a readiness result can be produced.
- Accepted LOW-2 narrowly: `None`, non-string, blank, whitespace-only, and bare
  string applicable-gate inputs are rejected instead of being stringified or
  iterated into misleading gate names.
- Not addressed by authority: LOW-1 unresolved-count drift beyond existing
  diagnostics, LOW-3 query optimization, and LOW-4's pre-existing
  `AMBIGUOUS_IDENTITY` schema-constraint issue. LOW-4 remains a future
  pre-existing issue. No PR 4c identity/matching, pricing, migration,
  vendor-rule, forecasting, procurement, PO, or Shopify-write scope was added.
- Exact final remediation test totals:
  `discovered=193; executed=193; passed=193; failures=0; errors=0; skips=0;
  expectedFailures=0; unexpectedSuccesses=0`. All registered modules met their
  updated per-module minima with no missing or unregistered module.
- Pinned `uv 0.12.3` lock validation passed; Python compilation passed for
  `main.py`, `procurement/src`, `procurement/tools`, and `procurement/tests`;
  `git diff --check` passed; 269 added remediation lines passed the changed-file
  secret scan; and no auth state or generated artifact is tracked.
- The sole authorized production verification used this exact SQL in one
  database-enforced read-only transaction:

  ```sql
  BEGIN TRANSACTION READ ONLY;
  WITH authoritative AS (
    SELECT catalog_sync_id, started_at, completed_at, status,
           pagination_complete, source_hash, live_rows_received,
           exact_current_ids, new_live_variants,
           shopify_reported_variant_count, unresolved_count
    FROM catalog_sync_runs
    ORDER BY started_at DESC, catalog_sync_id DESC
    LIMIT 1
  )
  SELECT current_setting('transaction_read_only') AS transaction_read_only,
         a.catalog_sync_id,
         a.started_at AT TIME ZONE 'UTC' AS started_at_utc,
         a.completed_at AT TIME ZONE 'UTC' AS completed_at_utc,
         a.status,
         a.pagination_complete,
         (a.source_hash IS NOT NULL AND btrim(a.source_hash) <> '')
           AS source_hash_present,
         a.live_rows_received,
         a.exact_current_ids,
         a.new_live_variants,
         a.shopify_reported_variant_count,
         a.unresolved_count AS recorded_unresolved_count,
         (SELECT COUNT(*)
            FROM catalog_reconciliation_items cri
           WHERE cri.catalog_sync_id = a.catalog_sync_id
             AND cri.blocking = TRUE
             AND cri.resolved_at IS NULL)
           AS live_unresolved_blocking_items
    FROM authoritative a;
  COMMIT;
  ```

- Production result: `transaction_read_only=on`;
  `catalog_sync_id=7e3ebb8b-a204-43fe-8304-fe3a21216a68`;
  `started_at_utc=2026-08-10 14:55:53.619347`;
  `completed_at_utc=2026-08-10 14:55:53.634178`; `status=COMPLETED`;
  `pagination_complete=true`; `source_hash_present=true`;
  `live_rows_received=1999`; `exact_current_ids=1999`;
  `new_live_variants=0`; `shopify_reported_variant_count=2003`;
  `recorded_unresolved_count=0`; `live_unresolved_blocking_items=0`.
  The remediated evaluator therefore remains `PASS` and exposes the +4
  reported-count drift diagnostically.
- The production transaction made zero writes. No readiness gate was updated,
  no catalog sync was run, and there was zero Shopify access and zero Shopify
  writes.
  Remediation made no migration, identity decision, PO generation/release, or
  deployment.
- Phase 4 remains **INCOMPLETE**. All 343 historical identity decisions remain
  untouched, `SALES_BACKFILL` remains operationally outstanding, no official
  phase milestone changed, and `procurement/docs/PHASE_STATUS.md` remains
  unchanged.

### Phase 3 catalog checkpoint

- `CATALOG_SYNC` is **PASS**, last checked `2026-08-10T14:55:53.634178Z`.
- Independently verified ACTIVE Shopify catalog: **1,999 variants**. The unfiltered Shopify-reported count remains 2,003 because it also includes four inactive variants.
- Current variants: 2,049 total = 1,999 `LIVE`/active + 46 `RETIRED_CONFIRMED`/inactive + 4 historical inactive-as-expected (`SEEDED`/inactive, archived in Shopify).
- The 46 retirements remain individually audited. Phase 4 did not change catalog identity or retirement decisions.

### Historical checkpoint — Phase 4 initial implementation and live run

- ShopifyQL access probe: **PASS** using configured Admin API `2026-07`; store timezone is `America/New_York`. No customer dimensions or Orders API fallback were used.
- Additive migration `procurement/db/006_phase4_sales_backfill.sql` is applied. It adds durable run/chunk/page checkpoints, run-to-fact observations, restatement evidence, complete control fields, and append-only historical-sales review decisions.
- Live run: `d389079c-eabf-49b5-a245-40a207025fd7`, started `2026-08-10T16:44:26.811525Z`, completed `2026-08-10T16:45:59.804015Z`.
- Requested range: **2024-11-28 through 2026-08-10** (current store-local date at execution).
- Coverage: **21/21 date chunks**, **70/70 structurally contiguous pages**, all pages/chunks complete; no parse error, duplicate observation, missing chunk, or coverage gap. Current-code local finalization re-proved page indexes, offsets, terminal-page structure, stored range, and run-creation date evidence without refetching Shopify.
- Durable source: **59,083 source rows = 59,083 unique natural facts**.
- Resolution: **55,971 resolved rows**, **3,112 unresolved rows**, **0 ambiguous rows**, **0 explicitly excluded rows**.
- At this historical checkpoint, the owner review queue contained **343
  unresolved identity groups**
  ranked by materiality (**341 material**, 2 zero-impact but retained). All 343
  owner decisions are now durably persisted, but source rows have not been
  re-resolved and the canonical aggregate has not been rebuilt.
- Browser review UI: `/procurement/historical-sales/review` (FastAPI route `/historical-sales/review`); JSON: `/procurement/historical-sales/review/items`. Decisions require actor, reason, and `RECONCILIATION_REVIEW_TOKEN`.
- Shopify source totals exactly equal persisted raw totals:
  - net items: **82,501.0000** source = **82,501.0000** raw;
  - net sales: **$1,300,975.14** source = **$1,300,975.14** raw.
- Canonical resolved totals: **78,815.0000 net items** and **$1,231,372.83 net sales**.
- Unresolved totals: **3,686.0000 net items** and **$69,602.31 net sales**; materiality is **3,696.0000 absolute units** and **$72,616.29 absolute sales**.
- Pre-rebuild excluded totals remain **0 items / $0.00**. There are now 343
  effective review decisions and exactly 8 active historical exclusions; they
  have not yet been applied to historical source resolution.
- Coverage, source persistence, idempotency, source/raw controls, resolution accounting, and canonical controls all reconcile. The canonical aggregate was rebuilt from this run's durable facts.
- At this historical checkpoint, Phase 4 workflow implementation, initial live
  fetch, owner-decision
  persistence, and independent persistence review are complete, but **Phase 4
  remains incomplete until separately authorized historical
  re-resolution/rebuild and gate reevaluation are complete**.

### Historical pre-closeout readiness and safety state

| Gate | Current status | Notes |
| --- | --- | --- |
| `CATALOG_SYNC` | `PASS` | Phase 3 catalog remains reconciled. |
| `SALES_BACKFILL` | `FAIL` | Owner decisions are persisted; historical re-resolution/rebuild and gate reevaluation have not run. |
| `VENDOR_RULES` | `FAIL` | Phase not started. |

- PO generation is **disabled**, blocked by `SALES_BACKFILL` and `VENDOR_RULES`; purchase-order count remains zero.
- Shopify remained strictly read-only. Phase 4 stored no customer fields/PII and made zero Shopify writes.
- Only the exact owner-approved identity decisions, exclusions, and safe uniform
  old-ID aliases were persisted; no automatic identity decision occurred.

## Historical checkpoint

- Phases 0–2 are complete; the historical seed contains 2,029 identities.
- Pre-retirement Phase 3 had 1,979 exact active historical/current IDs, 20 genuinely new active variants, 46 deleted historical identities, and 4 inactive-as-expected identities.
- Exact lookup plus deterministic continuity review found no credible current counterpart for all 46 deleted identities; human-authorized retirement was executed and audited before the successful post-retirement catalog sync.

## Historical / superseded authorization boundaries

The controlling current boundary is the forecast-evidence correction
descendant entry at the top of this handoff. The older boundaries below are retained only
as historical provenance and grant no present authority.

At the earlier `1920a16a6dc13a1b4357315f5049b938cbe7c0e2` snapshot,
Phase 5 Foundation UI was recorded as **COMPLETE**, while published-production
Phase 4 execution and independent post-action reconciliation remained
outstanding. G9 read-only preflight-mode implementation was recorded as
validated on `codex/phase4-production-preflight-mode` but unreviewed, unmerged
and not run in the published Scheduled Deployment. No deployment or production
connection was authorized; Phase 6 was paused on that prerequisite. The
then-recorded next action was ChatGPT implementation review and independent
adversarial review of G9 before PR authorization. Vendor Rules, inventory
snapshots, price books, forecasting, procurement, PO generation/release,
Shopify mutation and other downstream implementation were recorded as out of
scope.

The supplier-reader/QA lineage separately recorded an immediate owner review
of its frozen Daytime V5 review-only checkpoint, host-local evidence, pending
Claude-specific review and then-non-green PR #23 CI result. It granted no V5
merge, PR or operational authority. At the later
`74d864ab46df3bdd0f5aede510aa0c6d62ffbfeb` snapshot, corrective Phase 4
implementation/authority/review/merge/CI gates were recorded complete, while
production execution and independent post-action reconciliation were still
outstanding. Scheduled Deployment and production connection remained
unauthorized; Phase 6 was paused, and the downstream areas remained out of
scope.

These are retained historical boundaries only. The controlling current
boundary is the forecast-evidence correction descendant entry above and grants
no merge or operational authority.
