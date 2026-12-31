# Hermes Agent for Termux (unofficial build)

**[Hermes Agent](https://github.com/NousResearch/hermes-agent) 1.1.2 as a ready-made Termux package for 64-bit ARM Android phones. No compiling of Hermes on the phone.**

> **All credit for Hermes Agent goes to [Nous Research](https://nousresearch.com) and its contributors.**
> This repository only packages their work. It is a personal project, not affiliated with, endorsed or supported by Nous Research.
> If you like Hermes, please star [the original project](https://github.com/NousResearch/hermes-agent) first.

## Why this exists

The official Termux channel stopped at a 0.23.6 canary build from 4 December 2026
([issue 145354](https://github.com/NousResearch/hermes-agent/issues/145354)).
This repository builds the tagged 1.1.2 source with the project's own Termux scripts on GitHub Actions.
Once official Termux packages are back, use those instead.

## Requirements

- 64-bit ARM phone (`uname -m` shows `aarch64`)
- Standard [Termux](https://termux.dev) app with the prefix `/data/data/com.termux/files/usr`
- About 1.5 GB free storage: 206 MB download, about 950 MB installed
- Up-to-date Termux packages, because the build needs **OpenSSL 4**

On the 2 GB phone used for testing, Hermes took about 370 to 470 MB of memory when idle.

## Install

**Upgrading? Stop Hermes and back up `~/.hermes` first.** Version 1.1.2 changes the chat database, so do not open it with 0.23.6 afterwards.

```bash
pkg upgrade
pkg install curl openssl

cd ~
BASE=https://github.com/Sahil4Git/hermes-termux-build/releases/download/build-2-1
curl -fLO "$BASE/hermes-agent_1.1.2-1_aarch64.deb"
curl -fL "$BASE/SHA256SUMS" -o hermes-SHA256SUMS
sha256sum -c hermes-SHA256SUMS && dpkg -i hermes-agent_1.1.2-1_aarch64.deb

hermes --version
hermes setup
hermes --tui
```

Continue only if the checksum line says `OK`. The package is not signed; the checksum only shows that the download is intact.

## Known issues

| Problem | What to do |
|---|---|
| `libssl.so.4` not found | Termux still has OpenSSL 3. Run `pkg upgrade`. |
| Password sign-in to the web interface does not load (Android's Python has no `os.link`) | Use the workaround below. |
| "The Webapp is not built" | Install the prebuilt web app below. |
| Slow first start, plugins compiling on the phone | Set `allow_lazy_installs: false` under `security:` and `auto_apply: false` under `plugins:` in `~/.hermes/config.yaml`. This also stops automatic installation of optional features. |
| Telegram library missing | It is not in the package. Other optional integrations may be missing too. |

**Password sign-in workaround**

```bash
cat > "$PREFIX/lib/hermes-agent/venv/lib/python3.14/site-packages/android_hardlink.pth" <<'EOF'
import os, errno; hasattr(os, "link") or setattr(os, "link", lambda *a, **k: (_ for _ in ()).throw(OSError(errno.EOPNOTSUPP, "no hard links on Android")))
EOF
```

**Prebuilt web app**

```bash
cd ~
curl -fLO https://github.com/Sahil4Git/hermes-termux-build/releases/download/build-2-1/dist-webapp.tar.gz
tar -xzf dist-webapp.tar.gz -C "$PREFIX/lib/hermes-agent/app/apps/desktop"
```

Restart Hermes after either step.

## What was tested

- **Automated, in a clean Termux container:** fresh install, reinstall and upgrade from 0.23.6.
- **On one real phone** (Android 11, 2 GB RAM): 1.1.2 runs with chats, scheduled jobs and Telegram, after the sign-in workaround, an added Telegram library and a replaced encryption module (that phone still has OpenSSL 3). The files were unpacked by hand there, not installed with `dpkg`.
- **Not tested on a phone:** the exact install commands above, and this web app archive (the phone uses the web app from the official Docker image).

## How it is built

[`build.yml`](.github/workflows/build.yml) checks out the official `v1.1.2` tag, verifies its commit
(`d8778557d325ba4ad5c7da02ec9717c7e7b72e66`) and runs the upstream build scripts.
The Hermes source in the package is unmodified. [`fix_linkage.py`](fix_linkage.py) changes one check in the build tool only,
so that components link to `libpython3.14.so` instead of the forwarding stub `libpython3.so`.
Build logs are attached to each release.

To build it yourself, fork the repository and run the workflow from the **Actions** tab.

## Uninstall

```bash
pkg uninstall hermes-agent
```

Your settings and chats in `~/.hermes` stay.

## Credits

- **[Nous Research](https://nousresearch.com)** and the [Hermes Agent contributors](https://github.com/NousResearch/hermes-agent/graphs/contributors): Hermes Agent and its Termux build scripts
- **[Termux](https://github.com/termux)**: the Android terminal, packages and build container
- The people who reported and analysed the Termux problem in [issue 145354](https://github.com/NousResearch/hermes-agent/issues/145354)

## Licence

Hermes Agent is MIT licensed, Copyright (c) 2025 Nous Research; see the [upstream licence](https://github.com/NousResearch/hermes-agent/blob/v1.1.2/LICENSE),
including its notice on Google credentials for redistributions. Bundled third-party components keep their own licences.
The build files in this repository are also under the [MIT licence](LICENSE).

## Help

Problems with this package: [open an issue here](https://github.com/Sahil4Git/hermes-termux-build/issues), not with Nous Research.
General Hermes questions: [official documentation](https://hermesagent.com/docs/).

If this saved you some time, a star helps other Termux users find it.
