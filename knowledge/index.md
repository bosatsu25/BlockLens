# BlockLens Knowledge Index

## Authoritative current documents

Read these before implementation or review:

1. [`current/source-baseline.md`](current/source-baseline.md) — pinned source ZIP/RPO hashes, measured structure, current preset, M0 baseline status
2. [`current/capability-map.md`](current/capability-map.md) — completed M0 mapping of all 37 source capabilities, targets, state semantics, dependency counts, and licensing posture
3. [`current/capability-contract.tsv`](current/capability-contract.tsv) — machine-readable frozen 37-capability source contract used to bootstrap automated parity tests
4. [`current/source-raw-parity-audit.md`](current/source-raw-parity-audit.md) — raw RPO/source-file graph vs supplied BlockLens JAR audit, including the 337/336 sidecar distinction, 4,101 reachable assets, 95 residue candidates, and per-capability mapping
5. [`current/m1-baseline.md`](current/m1-baseline.md) — verified dual-version CI, artifact-size/SHA, reproducibility, Client GameTest, and BlockLens initialization baseline
6. [`current/product-spec.md`](current/product-spec.md) — original product goal and source-derived 37-capability baseline, supported Minecraft lines, non-goals
7. [`current/architecture.md`](current/architecture.md) — target runtime architecture and shared rendering/state design
8. [`current/versioning.md`](current/versioning.md) — Minecraft 26.1.2/26.2/26.3 multi-version build and adapter strategy
9. [`current/performance-strategy.md`](current/performance-strategy.md) — startup/load, resource reload, runtime, memory, and JAR-size budgets
10. [`current/migration-plan.md`](current/migration-plan.md) — original resource-pack-to-mod migration strategy and phases
11. [`current/chisetweaks-migration.md`](current/chisetweaks-migration.md) — post-v0.1.0 ChiseTweaks→BlockLens consolidation direction, P0 mapping, additive capability/target contract, and architecture invariants
12. [`current/stability-performance-review.md`](current/stability-performance-review.md) — post-v0.2.0 crash-safety, hot-path allocation, retained-memory, responsive-settings, real-client, and artifact-size evidence
13. [`current/quality-strategy.md`](current/quality-strategy.md) — automated tests, functional parity, rendering, compatibility, performance, and artifact gates
14. [`current/roadmap.md`](current/roadmap.md) — implementation order and acceptance criteria
15. [`current/engineering-loop.md`](current/engineering-loop.md) — authoritative Graph Loop for discovery, implementation, verification, diagnosis/fix cycles, PR/CI, and completion states
16. [`current/m3-visual-semantics.md`](current/m3-visual-semantics.md) — completed M3 source-derived visual intent, procedural cue policy, zero-scan model pipeline, resource-pack restoration rules, and verified dual-version framebuffer evidence
17. [`current/m4-visual-semantics.md`](current/m4-visual-semantics.md) — source-derived outline/fine-line semantics, original five-capability scope, and tripwire state contract
18. [`current/m4-m7-parity.md`](current/m4-m7-parity.md) — implemented M4–M6 core rendering, original unified 37-capability pipeline, dual-version M7 automated integration evidence, and explicit compatibility boundaries
19. [`current/m5-active-resource-pack.md`](current/m5-active-resource-pack.md) — deterministic non-vanilla active resource-pack preservation evidence, dual-version metrics, manual screenshot review, and explicit compatibility boundaries
20. [`current/m8-performance.md`](current/m8-performance.md) — dual-version resource-reload/allocation observations, Resource Highlight instruction-reuse hardening, raw CI evidence, and measurement limitations
21. [`current/release-readiness.md`](current/release-readiness.md) — M9/v0.1.0 and v0.2.0 release contracts, technology foundation, artifact baselines, licensing/security audit, exact-CI-artifact publishing, checksums, and compatibility support boundary

22. [`current/settings-ui.md`](current/settings-ui.md) — category-based native settings redesign, editing semantics, shared screen architecture and verification boundaries

23. [`current/client-test-shutdown.md`](current/client-test-shutdown.md) — bounded test-only Fabric world-close task pumping, delayed-close persistence regression and completion requirements

24. [`current/pack-information-parity.md`](current/pack-information-parity.md) — current decoration decal grammar that carries the source pack's information on every relevant face, fallback rules and residual differences

25. [`current/design-review-2026-10.md`](current/design-review-2026-10.md) — design review against the original resource pack: parity levels, cross-version structure, performance claims and open recommendations

26. [`current/ci-release.md`](current/ci-release.md) — CI verification scope per event, reuse of a verified PR tree on merge, and automatic patch releases that keep JARs only on the latest release

27. [`current/pack-cost-comparison.md`](current/pack-cost-comparison.md) — pack-vs-mod load, memory, meshing and frame cost comparison on all three lines, the clean-room structural twin of the source pack, and the claim rules

28. [`current/security.md`](current/security.md) — supply-chain and workflow security audit, the controls that keep it narrow, and the repository settings left to the owner

## Historical-baseline rule

The source M0 documents remain authoritative **historical baseline evidence** for the first 37 capabilities. Post-v0.1.0 additive product work must not rewrite those source facts.

`current/source-raw-parity-audit.md` provides an additional raw-file-level cross-check: the effective RPO behavior must remain completely mapped even though BlockLens intentionally does not redistribute the original JSON/PNG graph byte-for-byte.

Current runtime expansion and ChiseTweaks consolidation are tracked separately in `current/chisetweaks-migration.md`, Issue #22, and the later roadmap evidence.

## Rule

`current` is the source of truth.

If future documents are placed under `archive`, `deprecated`, or `superseded`, use them only for historical investigation. They must not override current behavior or architecture.

## Current feature inventory

- [`current/features.md`](current/features.md) — all 55 independent capabilities, English/Japanese names, behavior and defaults

- [Current three-version integration and visible UI runner](current/minecraft-26-3.md) — 26.3 adaptation, reviewed byte budget and verification status.

- [Owned runtime packaging decision](current/runtime-packaging.md) — preserved compiled bytes, bounded archive audit and packaged-client verification.

- [Bounded world analyzers](current/world-analyzers.md) — loaded-client work limits, numeric editing, memory/lifecycle boundaries and verification.
- [Client scene filters](current/scene-filter.md) — independent modes/lists, reversible rendering, bounded registry compilation and verification status.

- [Masa integration and standalone decision](current/masa-integration-decisions.md) — eight explicit scope exclusions, the historical read-only #36 candidate (retired by PR #60) and retained ChiseTweaks differences.

- [Builder Assist and Inspector](current/builder-assist.md) — three independent advisory tools and session references; retired Masa evidence is historical.
- [Bounded ore extensions](current/extension-compatibility.md) — versioned registration, synchronized tags and retained terrain-model limits.
- [External compatibility](current/external-compatibility.md) — exact Shader/Vulkan matrix and retired historical Masa evidence, private pack evidence and actual-backend checks.
- [Optional Sodium terrain adapter](current/sodium-terrain-compatibility.md) — exact version gating, retained ore models, block-filter precedence and native emission/image controls.
- [Remaining delivery and revised size contract](current/remaining-delivery.md) — size contract history (200 KiB from 2026-10-11, now 250 KiB from 2026-10-27), preserved gates and evidence links.

- [Supplied-pack parity reassessment](current/supplied-pack-parity-reassessment.md) — six-input audit, shared renderer, fail-closed evidence and remaining native behavior gaps.
- [Technique-driven test design](current/test-design-ctfl.md) — CTFL chapter 4 designs (equivalence partitioning, boundary values, decision tables, state transitions) over the common policies, their coverage items, equivalent mutants and the defect candidates they surfaced.
