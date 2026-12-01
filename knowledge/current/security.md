# Security posture and supply-chain audit

Status: current (2026-11-30). BlockLens is a client-only Fabric mod: it renders visual cues and edits
one local configuration file. This file records what was checked for malicious or tampered code, the
controls that keep it that way, and the decisions that belong to the repository owner.

## 1. Audit of 2026-11-30 (main `b186cc1`, v0.4.19)

No malicious code, tampered asset or leaked credential was found.

| Area | What was checked | Result |
| --- | --- | --- |
| Tracked binaries | Every tracked file by type; JAR, class, archive and executable formats | No JAR, class file, Gradle wrapper JAR or executable binary is tracked. The only archive is `scripts/source_pack_structure.jsonl.gz`. |
| Assets | All 17 PNGs chunk by chunk (CRC, chunk types, bytes after `IEND`); the gzip payload | Every PNG holds only standard chunks with valid CRCs and no trailing bytes. The gzip decodes to 4,745 JSON lines with no control bytes. |
| Shipped code | `common`, `fabric-shared` and the three version modules for network, process, class-loading, reflection, deserialization, native-library, thread and file-system calls | No network, process, reflection, deserialization, native or thread use. The only writes are `blocklens.properties` in Fabric's config directory: fixed name, 64 KiB read bound, temporary file in the same directory, atomic replace. |
| Mixins and entrypoints | Every `@Mixin` target, the mixin plugin, `fabric.mod.json` entrypoints | Targets are rendering and client-world classes (renderers, section compiler, sprite and model loading, entity storage). Nothing hooks login, session, chat or networking. The `Minecraft` mixin only clears BlockLens's own analyzer, scene-filter and builder-assist state when the level changes. |
| CI scripts | Python and PowerShell helpers for shell-outs, `eval`, deserialization, archive extraction, network | The only subprocess is the JDK `jfr` tool with an argument list. Downloads exist only in the two compatibility preparers. |
| Test downloads | Third-party mods for the shader, Vulkan and BBE matrices | Pinned by size, SHA-256 and SHA-512; HTTPS to `cdn.modrinth.com` / `api.modrinth.com` only, redirects rejected, responses size-bounded. |
| Workflows | Triggers, token permissions, action pinning, credential persistence, expression injection, secrets | Entry points are `pull_request` (fork code runs with a read-only token and no secrets), `push` to `main` only, `workflow_dispatch` (needs repository write access) and `workflow_call` between these workflows; no `pull_request_target`, `workflow_run` or comment trigger. Every workflow defaults to `contents: read`; only the release job writes (`contents: write`, reached only from a `main` push or a manual run); every action pinned to a commit SHA; every checkout uses `persist-credentials: false`; no secrets; only boolean inputs are expanded. |
| History | All 699 commits for provider token patterns, private keys and credential-like file names; files ever added | No credential. The only private-key strings are the release audit's own block list. No binary was ever committed. |
| Build dependencies | Plugin and dependency versions, repository list | Every version is fixed (no dynamic or snapshot versions). One gap, fixed below: the TerraformersMC repository could answer for any group. |

## 2. Controls

- **Repository content filters.** When Central (or its mirror) answers 404, Gradle asks the next
  repository for the same coordinates; on 2026-11-20 CI runners saw exactly such 404s, and Gradle
  then searched `maven.terraformersmc.com` for Guava, Netty and Log4j POMs. `build.gradle` now
  limits TerraformersMC to `com.terraformersmc` groups and Modrinth to `maven.modrinth`. Maven
  Central, Google's mirror of it and the Fabric repository stay unfiltered: Loom resolves its own
  toolchain (ASM, Mixin, Mercury, Tiny tools) from the Fabric repository.
- **Runtime artifact audit.** The release JAR may contain exactly one owned `blocklens-runtime`
  container; third-party containers, sources, local paths, logs, saves and secret markers are
  rejected ([runtime-packaging.md](runtime-packaging.md), [release-readiness.md](release-readiness.md)).
  Every release carries `SHA256SUMS.txt` for its JARs ([ci-release.md](ci-release.md)).
- **Contract.** `scripts/test_workflow_security.py` fails if an action is not pinned to a commit SHA;
  a workflow gains a trigger outside its allowlist (above) or `push` stops being limited to `main`;
  a workflow's default token is more than `contents: read`; any job but `release` gains a write
  permission or uses a shorthand such as `write-all`; a checkout keeps credentials; a workflow
  expands a secret or a pull request's title, body or branch name; a third-party Gradle repository
  loses its content filter; the plugin repositories in `settings.gradle` differ from Fabric, the
  Gradle Plugin Portal, Google's Central mirror and Central; a repository is declared anywhere but
  `build.gradle` and `settings.gradle`; or a dependency, plugin or `gradle.properties` version
  becomes dynamic.
- **Reporting.** [`SECURITY.md`](../../SECURITY.md) says how to report a vulnerability privately.

## 3. Owner decisions (repository settings, not source)

These settings are off as of 2026-11-30 and only the repository owner can change them:

| Setting | Effect | Cost |
| --- | --- | --- |
| Secret scanning and push protection | GitHub scans pushes and history for provider tokens and blocks pushes that contain one. Free for public repositories. | None in normal work. |
| Private vulnerability reporting | Enables the "Report a vulnerability" button that `SECURITY.md` points to. | Reports arrive as private advisories to triage. |
| Branch protection or a ruleset on `main` | Require `verified / full matrix`, block force-push and deletion. | Merges must wait for the check (the current practice already does). |
| Gradle dependency verification (`gradle/verification-metadata.xml`) | Gradle refuses any dependency or plugin whose SHA-256 differs from the recorded one, whichever repository served it. The strongest defense against a tampered artifact. | Must be generated in CI (the build repositories are unreachable from the development sandbox) with Loom's generated Minecraft artifacts trusted, and regenerated on every Loom, Fabric API, Mod Menu or Minecraft bump. |
