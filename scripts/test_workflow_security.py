"""Supply-chain and workflow security contract (knowledge/current/security.md).

Pull requests from forks run this repository's workflows with a read-only token, and a main merge
publishes release JARs that players install. These rules keep what a workflow can do, and where
the build may fetch code from, as narrow as the audit of 2026-11-30 found them.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
# The only grant beyond read: the release job publishes the GitHub Release.
WRITE_GRANTS = {("ci.yml", "release", "contents")}
# Repositories every Gradle build already trusts for arbitrary groups: Maven Central, Google's mirror
# of it, the Gradle Plugin Portal and the Fabric repository (Loom and the Minecraft toolchain).
UNFILTERED_REPOSITORIES = {
    "https://maven-central.storage-download.googleapis.com/maven2/",
    "https://maven.fabricmc.net/",
}
# Every entry point a workflow may have. pull_request runs fork code with a read-only token and no
# secrets; push runs only for main; workflow_dispatch needs write access to the repository;
# workflow_call is reachable only from these workflows.
ALLOWED_TRIGGERS = {
    "ci.yml": {"pull_request", "push", "workflow_dispatch"},
    "bbe-compatibility.yml": {"workflow_call", "workflow_dispatch"},
    "external-compatibility.yml": {"workflow_call", "workflow_dispatch"},
    "connected-native.yml": {"workflow_call"},
    "pack-cost.yml": {"workflow_call"},
}


def code_lines(path):
    """Yields (number, line) with YAML comments removed."""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        yield number, line.split(" #", 1)[0].rstrip() if not line.lstrip().startswith("#") else ""


def job_permissions(path):
    """Maps each job id to its {permission: level} block, if it declares one."""
    jobs, job, in_jobs, in_permissions = {}, None, False, False
    for _, line in code_lines(path):
        if line == "jobs:":
            in_jobs = True
            continue
        if not in_jobs:
            continue
        found = re.match(r"^  ([a-z][a-z0-9_-]*):$", line)
        if found:
            job, in_permissions = found.group(1), False
            continue
        if job and line == "    permissions:":
            jobs[job], in_permissions = {}, True
            continue
        scalar = re.match(r"^    permissions: *(\S.*)$", line)
        if job and scalar:
            # write-all, read-all or an inline mapping: record it so the caller rejects it.
            jobs[job] = {"<scalar>": scalar.group(1)}
            continue
        if in_permissions:
            entry = re.match(r"^      ([a-z-]+): *([a-z-]+)$", line)
            if entry:
                jobs[job][entry.group(1)] = entry.group(2)
            elif line.strip():
                in_permissions = False
    return jobs


class WorkflowSecurityTest(unittest.TestCase):
    def test_every_workflow_is_inspected(self):
        self.assertGreaterEqual(len(WORKFLOWS), 5)

    def test_every_action_is_pinned_to_a_full_commit_sha(self):
        for path in WORKFLOWS:
            for number, line in code_lines(path):
                used = re.search(r"\buses: *(\S+)", line)
                if not used or used.group(1).startswith("./"):
                    continue
                self.assertRegex(used.group(1), r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}$",
                                 f"{path.name}:{number} must pin a commit SHA, not a tag or branch")

    def test_every_trigger_is_on_the_allowlist(self):
        # pull_request_target, workflow_run and comment triggers run with the base repository's token
        # and secrets, so a pull request could steer them.
        self.assertEqual(set(ALLOWED_TRIGGERS), {path.name for path in WORKFLOWS}, "a workflow was added or renamed")
        for path in WORKFLOWS:
            lines = [line for _, line in code_lines(path)]
            self.assertIn("on:", lines, f"{path.name} must use the block form of on:")
            triggers = set()
            for line in lines[lines.index("on:") + 1:]:
                if line and not line.startswith(" "):
                    break
                found = re.match(r"^  ([a-z_]+):", line)
                if found:
                    triggers.add(found.group(1))
            self.assertEqual(ALLOWED_TRIGGERS[path.name], triggers, path.name)
        ci = [line for _, line in code_lines(WORKFLOWS[[p.name for p in WORKFLOWS].index("ci.yml")])]
        push = ci.index("  push:")
        self.assertEqual(["    branches:", "      - main"], ci[push + 1:push + 3], "push runs only for main")

    def test_every_workflow_defaults_to_a_read_only_token(self):
        for path in WORKFLOWS:
            lines = [line for _, line in code_lines(path)]
            self.assertIn("permissions:", lines, f"{path.name} needs a top-level permissions block")
            start = lines.index("permissions:")
            block = []
            for line in lines[start + 1:]:
                if not line.startswith("  ") or not line.strip():
                    break
                block.append(line.strip())
            self.assertEqual(["contents: read"], block, path.name)

    def test_only_the_release_job_may_write(self):
        grants = set()
        for path in WORKFLOWS:
            for job, permissions in job_permissions(path).items():
                self.assertNotIn("<scalar>", permissions,
                                 f"{path.name}:{job} must list permissions one by one, not {permissions.get('<scalar>')}")
                for permission, level in permissions.items():
                    self.assertIn(level, ("read", "write", "none"), f"{path.name}:{job}:{permission}")
                    if level == "write":
                        grants.add((path.name, job, permission))
        self.assertEqual(WRITE_GRANTS, grants)

    def test_checkouts_do_not_leave_the_token_in_the_workspace(self):
        for path in WORKFLOWS:
            lines = [line for _, line in code_lines(path)]
            for index, line in enumerate(lines):
                if "uses: actions/checkout@" not in line:
                    continue
                step = []
                for following in lines[index + 1:]:
                    if re.match(r"^\s*- ", following) or re.match(r"^  \S", following):
                        break
                    step.append(following.strip())
                self.assertIn("persist-credentials: false", step, f"{path.name}:{index + 1}")

    def test_no_secret_and_no_attacker_controlled_text_is_expanded(self):
        # A pull request's title, body or branch name expanded inside `run:` becomes shell code.
        untrusted = re.compile(r"\$\{\{[^}]*(github\.head_ref|github\.event\.(pull_request\.(title|body|head\.ref"
                               r"|head\.label)|issue|comment|review|head_commit|commits|discussion))")
        for path in WORKFLOWS:
            for number, line in code_lines(path):
                self.assertNotRegex(line, untrusted, f"{path.name}:{number}")
                self.assertNotIn("secrets.", line, f"{path.name}:{number}: use the job token, not secrets")


class BuildRepositorySecurityTest(unittest.TestCase):
    def test_third_party_repositories_serve_only_their_own_groups(self):
        # When Central answers 404, Gradle asks the next repository for the same coordinates, so an
        # unfiltered third-party repository could substitute any artifact the build resolves.
        text = (ROOT / "build.gradle").read_text(encoding="utf-8")
        urls = set()
        for start in [found.start() for found in re.finditer(r"\bmaven \{", text)]:
            depth, end = 0, start
            for end in range(text.index("{", start), len(text)):
                depth += {"{": 1, "}": -1}.get(text[end], 0)
                if depth == 0:
                    break
            block = text[start:end + 1]
            url = re.search(r"url = '([^']+)'", block).group(1)
            urls.add(url)
            if url not in UNFILTERED_REPOSITORIES:
                self.assertRegex(block, r"content \{\s*includeGroup", f"{url} must declare a content filter")
        self.assertIn("https://maven.terraformersmc.com/", urls)
        self.assertIn("https://api.modrinth.com/maven", urls)

    def test_plugin_repositories_are_the_allowlisted_ones(self):
        # Plugins run as build code; settings.gradle may only name these sources.
        text = (ROOT / "settings.gradle").read_text(encoding="utf-8")
        block = text[text.index("pluginManagement {"):text.index("rootProject.name")]
        entries = [line.strip() for line in block.splitlines()
                   if line.strip() and not line.strip().startswith("//")
                   and line.strip() not in ("pluginManagement {", "repositories {", "}")]
        self.assertEqual([
            "maven { url = 'https://maven.fabricmc.net/' }",
            "gradlePluginPortal()",
            "maven { url = 'https://maven-central.storage-download.googleapis.com/maven2/' }",
            "mavenCentral()",
        ], entries)

    def test_repositories_are_declared_only_in_the_two_audited_places(self):
        files = sorted(ROOT.glob("*.gradle")) + sorted(ROOT.glob("*/build.gradle")) \
            + sorted((ROOT / "gradle").glob("*.gradle")) + sorted((ROOT / "versions").glob("*/build.gradle"))
        declaring = sorted(path.relative_to(ROOT).as_posix() for path in files
                           if re.search(r"^\s*repositories\s*\{", path.read_text(encoding="utf-8"), re.M))
        self.assertEqual(["build.gradle", "settings.gradle"], declaring)

    def test_version_properties_are_fixed(self):
        # Build files interpolate these, so a dynamic selector here would pass the declaration check.
        dynamic = re.compile(r"(latest\.|SNAPSHOT|\+$|[\[\]()]|^\s*$)")
        properties = {}
        for line in (ROOT / "gradle.properties").read_text(encoding="utf-8").splitlines():
            found = re.match(r"^([a-z0-9_]+)=(.*)$", line)
            if found:
                properties[found.group(1)] = found.group(2)
        versions = {key: value for key, value in properties.items()
                    if key.endswith("_version") or key.startswith("fabric_api_")}
        self.assertTrue({"loom_version", "loader_version", "modmenu_version", "fabric_api_26_3"} <= set(versions))
        for key, value in versions.items():
            self.assertNotRegex(value, dynamic, f"gradle.properties {key}={value}")

    def test_every_dependency_and_plugin_version_is_fixed(self):
        files = [ROOT / "build.gradle", ROOT / "settings.gradle", ROOT / "common" / "build.gradle"]
        files += sorted((ROOT / "gradle").glob("*.gradle")) + sorted((ROOT / "versions").glob("*/build.gradle"))
        for path in files:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if line.strip().startswith("//"):
                    continue
                self.assertNotRegex(line, r"['\"][\w.-]+:[\w.-]+:[^'\"]*(latest\.|-SNAPSHOT|\+['\"]|[\[\]()])",
                                    f"{path.relative_to(ROOT)}:{number}")
                self.assertNotRegex(line, r"version ['\"][^'\"]*\+['\"]", f"{path.relative_to(ROOT)}:{number}")


if __name__ == "__main__":
    unittest.main()
