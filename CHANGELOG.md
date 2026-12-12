# Changelog

## 0.20.4 — 2026-12-12

- Keep successful Stop and SubagentStop reports quiet while retaining the inline card, private files, failure warnings and budget decisions.
- Suppress routine pin confirmations in the two startup commands. Install the package and review SessionStart and UserPromptSubmit in /hooks. The signed runtime contract and existing pins are unchanged.

## 0.20.3 — 2026-12-12

- Give each paired review one owner and defer overlapping fixes or reverse reviews. Keep deferred ranges queued without advancing the cursor.
- Bind relay receipts to the offered range and route paired review commands through the signed runtime.

## 0.20.2 — 2026-12-12

- Resume automatic reports at the 10,000-turn limit by archiving up to 1,000 completed reports in the same private timing database. Keep active turns, pending reconciliations and report files in place.
- Preserve archived turn deduplication and previous-turn quota lookup. Existing signed Task pins remain unchanged.

## 0.20.1 - 2026-10-31

- Ship the Codex sensing, accounting diagnostics and cross-Task workflow observation features from the 0.20.0 candidate.
- Verify diagnostic rendering in the receipt's actual locale, fixing the English Linux CI failure without changing accounting behavior.

## 0.20.0 - 2026-10-31 (unpublished candidate)

- Expand workflow observation to 32 explicit roots/Tasks with eight-target native-status batches, preserving scope and healthy peers when one exact UUID disappears.
- Read verified small appends incrementally, retain unconfirmed failures across source gaps, and add per-cursor bounded backoff, explicit probes and structured observation errors.
- Detect native tool failures, repeats and shared diagnostic signatures across Tasks; emit read-only response plans, matching-success recovery and observer-command isolation without workflow control effects.
- Distinguish native counter identity conflicts from counter resets in turn cards and receipts; retain fixed diagnostic codes and unknown usage without accepting cross-Task trace roots.
- Stop completion reconciliation after the first witnessed identity conflict, publish a diagnostic revision in the original Stop scope, and preserve immutable Stop artifacts.
- Resolve absent hook paths through one exact native catalog hint; recognize archive relocation only for the original Task, device and positive inode, without replacing the Start baseline or accepting replacement files.
- Strengthen sensing with explicit structured-result metadata, pending states, coverage reasons and installation-wide observer health; malformed or lost evidence never silently regains completeness.
- Add a bounded observer circuit, single recovery probe, reentry/internal-probe isolation, clock-discontinuity handling and generation-based gap recovery without changing budget decisions.
- Harden exec stream identity, duplicate lifecycle, EOF and oversized-tail handling; uncertain lifecycle coverage makes invocation usage unknown. Back off and stop foreground watches after three unavailable reads.
- Back up and transactionally migrate observation schema 1 to 2, preserving history while excluding unverified legacy baselines.
- Add Codex-specific progress advisories for recurring failure fingerprints across changed calls or edits, with successful-check resets, per-turn cooldowns and a two-advisory limit.
- Learn bounded project-local check baselines separately for parent and agent turns; stopped turns without a successful local check do not train them.
- Report observed capability attempts, coverage gaps and fixed environment advice without storing command or transcript content, calling a model, changing settings or starting a budget.
- Add an explicit local Codex input probe with temporary capability overrides. Report input/schema bytes when exposed; token savings and charges stay unknown.
- Isolate bounded optimization observations from the shared budget ledger and preserve existing hook definitions and fail-closed budget decisions.

## 0.19.14 - 2026-10-18

- Complete the concurrent-hook repairs from the earlier candidates with WAL-backed Publisher state so cold writes do not block immutable pinned reads during rollback-journal commits.
- Preserve existing publisher rows and retry only bounded BUSY failures during the first journal transition; other failures propagate and close the connection.
- Bound necessary Publisher writes at 1.5 seconds to tolerate brief writer descheduling while retaining fail-closed behavior after exhaustion.
- Preserve FULL synchronization, signature checks, shared budget accounting and synchronous hook timeouts.

## 0.19.13 - 2026-10-18 (preview)

- Include the concurrent Publisher, bounded WAL startup and safe bootstrap upgrade repairs from the unpublished 0.19.12 candidate.
- Avoid rewriting identical retained release manifests during cold-start races.
- Preserve atomic ledger health/counter checks while omitting durable writes for identical cumulative observations; changed components and health recovery are still recorded.
- Add repeated 24-process Linux replay and safe test-only SQLite diagnostics.

## 0.19.12 - 2026-10-18 (unpublished candidate)

- Avoid publisher write locks for pinned Task reads and repeated package seeding; verify runtimes outside short pin transactions and recheck concurrent activation.
- Recover bounded first-open WAL contention without suppressing ledger failures or changing budget accounting.
- Preserve fail-closed hook behavior and classify SQLite failures without exposing private error text.
- Retain older reviewed bootstraps during package upgrades without reactivating them through a mismatched installer; complete cache integrity checks before prewarming new bytes.
- This bootstrap change requires a signed package update and renewed native hook review.

## 0.19.11 - 2026-10-10

- Read complete hook and reconciliation JSON without the fixed 2 MiB input limit; preserve Governor policy decisions and run ceilings.
- Classify bootstrap failures by phase and report input validation codes, exception classes and byte counts without exposing input or exception text. Malformed JSON is no longer reported as an unavailable runtime.
- Give the synchronous `Stop` and `SubagentStop` hooks 10 seconds to finish their bounded usage snapshots; keep other hook timeouts at 3 seconds and preserve the exact Stop boundary.

## 0.19.10 - 2026-09-29

- Scope budget CLI inspection to `CODEX_SESSION_ID` with `show current`; an unconfigured session reports `not_configured` even when older runs exist.
- Require `--all-tasks` for `list` and `latest` to prevent an unrelated run from being mistaken for the current Task. Label cross-Task `show` output explicitly.
- Update the Run Budget skill and multilingual examples to distinguish current-session checks from cross-Task history. Hook policy and ledger data are unchanged.

## 0.19.9 - 2026-09-26

- Relocate a verified subagent's inherited root-Task visualization directory into the subagent's own native visualization root, using the child's UUIDv7 UTC date and preserving safe subdirectories.
- If that relocated destination is denied by the sandbox, attempt one checked write under the child's catalog workspace at `work/codex-usage-cards`, reusing the same snapshot and returning its actual file reference.
- Preserve existing snapshots, parent output, native identity checks, budget enforcement and hook definitions; reject unrelated roots, traversal and symlinks without expanding Desktop read permissions.

## 0.19.8 - 2026-09-26

- Put usage-card eligibility before its preview command. Exact-output, JSON-only, code-only, and schema-constrained answers explicitly skip both the preview and its reference.
- Request only the agent's own unchanged visualization reference on its own line in eligible parent and subagent final replies; exclude forwarded references.
- Emit compact reference JSON while preserving its payload and path.
- Preserve report identity, lifecycle, budget decisions, and hook definitions.

## 0.19.7 - 2026-09-26

- Delimit automatic usage-card instructions and scope ownership, quiet skips, and report-handling limits to the final-answer footer.
- Tell the agent to continue the user's task normally; retain parent and subagent card attribution without the ambiguous parent-command warning.
- Preserve report lifecycle, budget decisions, hook definitions, and existing Task runtime pins. The revised instruction still uses model context and does not guarantee distraction-free behavior.

## 0.19.6 - 2026-09-26

- Request JSON code blocks consistently in paired review prompts, Task creation and later relays, keeping usage-card references outside the block.
- Keep a durable, hashed child revocation when native parent metadata conflicts, including when no request has been cached yet.
- Reject delayed scans atomically after revocation and recheck revocations before collecting subtotals. An ordinary matching scan cannot restore an unverified child's usage.
- Bound revocation storage without discarding exclusion evidence; unreadable or saturated revocation state preserves partial or unavailable reporting.
- Reject explicit baseline roles that contradict child lineage, unknown roles and absent role evidence, while preserving supported legacy starts.
- Skip Stop observation and descendant collection when the original identity cannot be verified, retaining the Start scope and unavailable totals.
- Close the readonly timing-index connection after quota observation, including early returns.

## 0.19.5 - 2026-09-26

- Reject contradictory parent metadata for the same child, including previously cached usage, while retaining valid copied-parent history.
- Bind child timing baselines to the original shared root; preview, Stop and completion reconciliation reject changed or missing root evidence.
- Label child cards and Markdown/HTML receipts with their own usage and descendant subtotals, show the direct parent and matching selector, and localize the scope in all nine report languages.
- Preserve the existing hook definitions, shared root budget and policy decisions. Existing Tasks remain pinned to their prior runtime.

## 0.19.4 - 2026-09-26

- Bound SQLite write contention across concurrent Task starts with one shared deadline below the native hook timeout. Slow storage no longer drops otherwise valid start baselines at the prior short lock wait.
- Preserve the 0.19.3 child-agent reporting contract and existing hook definitions, budget decisions, and private state boundaries.

## 0.19.3 - 2026-09-26

- Give verified subagents their own pre-final usage cards and private SubagentStop receipts, keyed by the child's native Task and turn while preserving the parent-shared budget run key.
- Keep bounded child evidence in ancestor turn cards and Task-tree reports without double-counting a child's own report; missing counters or lineage remain partial or unknown.
- Extend bounded completion reconciliation to child receipts. Reporting does not change Governor decisions, start another model turn, or allocate account quota to a child.
- Use the existing trusted SubagentStart/SubagentStop hook definitions with a compatible signed runtime; new Tasks load the updated runtime, while pinned Tasks retain their prior behavior.

## 0.19.2

- Mark cross-project Task coordination experimental, with a global switch and a switch for each pair.
- Let users register multiple named pairs of exact local Codex project roots; each pair keeps its own remote-main cursors, pending reviews, and one-to-one Task bindings. A project may appear in several pairs.
- Preserve the existing single pair and its private state as `default`; fresh named pairs start disabled.
- Scope the pre-push history audit to pushed commits while keeping CI's full reachable-history audit; make the detached report-reader test wait for cleanup.

## 0.19.1

- Replace timed paired-repository polling with a deterministic, project-scoped `Stop` hook check. An observed source change continues the existing Task to open a native receiving-project review Task.
- Keep manual remote scans for changes that occur outside a paired Task; remove the ten-minute model heartbeat and local periodic scanner from the supported setup.
- Bind newly paired Tasks one-to-one and relay later Stop summaries to the same counterpart. Hash stored Task identities, reserve sends before dispatch, and suppress the receiving Task's immediate echo.

## 0.19.0

- Add an opt-in paired-project watcher that checks two remote `main` branches and queues an exact source range for a Codex App heartbeat to open a review Task in the opposite project.
- Keep exact SHA cursors and uncertain dispatches pending so unattended scans do not duplicate Tasks; require an explicit decision or retry to recover.
- Keep the coordinator outside hook execution and budget policy. It does not copy code or change either plugin's reporting and governance boundaries.

## 0.18.0

- Add per-window cache-read share and request counts to Task reports, with localized Markdown and HTML summaries.
- Count explicitly observed model, reasoning-effort, and service-tier changes between ordered adjacent requests in the same Task.
- Keep missing settings and timestamp ties unresolved; local observations do not diagnose server-side cache misses or estimate savings.

## 0.17.0

- Add fixed publisher-trust hooks with signed runtime and CLI updates, enabled by default.
- Verify RSA-3072/SHA-256 release signatures, runtime digests and bootstrap compatibility; reject replayed releases.
- Pin each Task to its starting runtime, retain the previous version, and provide status, on/off, update and rollback controls.
- Preserve native hook trust across routine updates; new entry definitions still need one user review.
- Keep the independent hook-trust reminder and all existing reporting/governance policies.

## 0.16.0

- Fix the repository retention updater to recognize and validate the separate
  reminder hook without changing trust or relaxing runtime identity checks.

- Add first-prompt update and native hook-trust notices with private deduplication,
  a bounded version cache, and separate unknown states.
- Keep a standalone reminder definition stable across main-runtime updates so it
  can explain CLI `codex` → `/hooks` reauthorization while changed hooks are skipped.
- Add `updates check` for manual read-back before hook trust; no auto-update,
  auto-trust, model calls, or policy changes.

## 0.15.0

- Add project-scoped exec activity lists, foreground change monitoring and an optional
  launcher with private start/exit receipts, including ephemeral runs.
- Add nonblocking, deduplicated hook notices at tool-return boundaries.
- Keep launcher attribution, native child lineage and usage scopes distinct;
  preserve unknown/partial observations and all existing budget decisions.


All notable changes to this project are documented here.

## 0.14.1 - 2026-09-13

- Separate native request/thread counters from legacy `token_count` events before reset detection. Different historical baselines no longer produce a false counter-reset result.
- Prefer a validated native counter for the selected turn even when a later legacy event uses a different total. Native turn usage remains available without subtracting incompatible sources; fallback subtraction requires matching sources.
- Preserve same-source counter regression, malformed native turn counters, source identity and completion-boundary checks. Store `counter_source` in preview, Stop and completion evidence; budget governance is unchanged.

## 0.14.0 - 2026-09-13

- Add one bounded, report-only completion check after an eligible Stop: at most eight reads with a 25-second process deadline, no model calls or Governor events.
- Require the selected turn's explicit native completion boundary before publishing revision 2, excluding later-turn counters and preserving the original child window and quota observation.
- Preserve the original Stop JSON/HTML/Markdown and inline snapshot; point the report index to a separate completion revision. Reports show revision, completion status and update time.
- Reject foreign transcript identities at start and Stop, and retain unknown/partial accounting when completion, baseline, counter or child evidence is insufficient.
- Record the mobile A/B result: a newly emitted reference loaded revised contents, while the original inline card retained its prior snapshot. Task reentry is not a promised refresh route.

## 0.13.4 - 2026-09-13

- Fix inline report text disappearing when a remote host omits or misbinds its theme variables. Pair browser system foreground/background colors and scope text styles to each card.
- Preserve report accounting, governance, and pinned runtimes. Start a new Task after updating to load the new template; existing cards remain unchanged.
- Share the rendering fix with Codex Usage Reports 0.1.1. Browser regression covers Chromium/WebKit, mobile/desktop widths, both themes, and four locales; actual iPhone remote read-back remains unverified.

## 0.2.1 - 2026-09-06

- Add an update helper that snapshots installed plugin versions and restores
  removed versions after both successful and failed installs, preserving hook
  paths still used by older tasks.
- Document idle-task updates and persistent recovery copies; do not alter hook
  trust, enabled states, or governance policy during installation.
- Validate retained old/new hooks and a real Codex exec lifecycle after recovery.

## 0.2.0 - 2026-09-06

- Add a read-only `audit` command for existing Codex task/tool transcripts.
- Separate deduplicated request usage from cumulative snapshots; expose cache
  usage, cumulative decreases, accounting differences, and largest requests.
- Report tool output sizes, observed spans, repeated calls and post-compaction
  repetitions without exporting raw tool data or opening the governance ledger.
- Validate against recent real task records; retain existing enforcement limits.

## 0.1.1 - 2026-09-03

- Make the repository validator compatible with the declared Python 3.10 minimum.

## 0.1.0 - 2026-09-03

- Add a dependency-free Codex Plugin with lifecycle hooks and a run-budget skill.
- Add an atomic SQLite ledger shared by parent and descendant agents.
- Reconcile transcript token totals into privacy-preserving lineage events.
- Add deterministic token, tool, output, repeat, concurrency, and subagent policies.
- Add STEER guidance, HALT/resume/off controls, fail-closed markers, and an operator CLI.
- Add concurrency, privacy, protocol, and policy tests.
