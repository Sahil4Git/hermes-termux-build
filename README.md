# Hermes Agent for Termux (unofficial build)

Builds the unmodified, tagged source of
[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) as a
Termux package with the project's own build scripts, because the official
Termux package is currently not published for new versions.

`fix_linkage.py` corrects one check in the build tool (not in Hermes itself): it links
components to `libpython3.14.so` instead of the forwarding stub `libpython3.so`.

This is a personal build, not affiliated with or supported by Nous Research.
Results are under Releases.
