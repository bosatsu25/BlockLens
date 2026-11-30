# Security policy

BlockLens is a client-only Fabric mod. It makes no network connections, runs no external processes
and writes only its own `blocklens.properties` in the game's config directory.

## Supported versions

Only the latest release receives fixes. Every verified main merge that changes more than
documentation publishes a new 0.4.N patch with `SHA256SUMS.txt`
([latest release](https://github.com/bosatsu25/BlockLens/releases/latest)).

## Verifying a download

Download JARs only from this repository's GitHub Releases, and compare each JAR's SHA-256 with the
release's `SHA256SUMS.txt`:

```sh
sha256sum -c SHA256SUMS.txt --ignore-missing
```

A BlockLens JAR found anywhere else, or one that does not match, is not ours.

## Reporting a vulnerability

Report privately through GitHub: the repository's **Security** tab, **Report a vulnerability**. If
that button is not available, open an issue that says only that you have a security report and asks
for a private channel; do not put the details in the issue.

Please include the BlockLens version, the Minecraft version and the steps to reproduce.

The audit record and the controls that keep the build and workflows narrow are in
[knowledge/current/security.md](knowledge/current/security.md).
