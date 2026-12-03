# c47-cg: C47 (R47) for the fx-CG50

**First, every session: read `NEXT.md`.** It is the list of pending work and what is waiting
on the user. Update it when something is done or found, in the same commit.

README.md explains how the port works; docs/KEYS.md the keys.

## Rules

- `upstream/` is generated (a checkout of the pinned C47 commit with `patches/` applied) and
  reset by every `tools/sync_upstream.py`: never edit it in place to keep a change. A change to
  C47 is a patch in `patches/` (edit in `upstream/`, then `git -C upstream diff` into the patch,
  as described in the patch files' history), re-applied by the sync script.
- `upstream/AGENTS.md` is C47's rule book for contributions to C47 itself (merge requests to
  gitlab.com/rpncalculators/c43). It applies to text and code sent there, not to this repo.
- Keep the tests green: the PC build (`tools/build_host.py --mini-gmp` and the key scripts in
  `tests/`), and after a C47 update the big-endian run (`tools/test_bigendian.py --arch ppc`,
  which must fail only the known width-dependent tests, identically on both CPUs).

## Toolchain

fxSDK + gint + fxlibc + sh-elf-gcc in `~/.local` (bin on PATH). The PC side also needs meson,
ninja, freetype2, gmp, gtk+-3.0 and xlsxio's `xlsxio_xlsx2csv` (built from source).

**In a fresh cloud session** (nothing installed): the private repo **fxprgm/cg-toolchain** holds
a prebuilt archive of the CG50 toolchain (fxSDK 2.11, gint 2.11, GCC 14.1; 40 MB). Attach it
(add_repo, read access), clone it next to this repo as `../cg-toolchain`, then
`python3 tools/setup_env.py`: apt packages, xlsxio, and the toolchain unpacked into
`~/.local`, in a few minutes. A build with it is identical to one with a toolchain built from
source. Its gint is 2.11.0 + upstream commit 2700096 (the display of new fx-CG50s, issue #2):
setup_env.py adds that commit to a gint that lacks it (one built from source, or an older
archive).

Without that repo (or to update the toolchain): build it with GiteaPC, over an hour, mostly
fetching from Planet Casio's forge, which sometimes answers 503 (retry):
`giteapc install -y Lephenixnoir/fxsdk Lephenixnoir/sh-elf-binutils Lephenixnoir/sh-elf-gcc`,
then `Lephenixnoir/OpenLibm Vhex-Kernel-Core/fxlibc`, `Lephenixnoir/sh-elf-gcc` again,
`Lephenixnoir/gint`. Repack with the file list in cg-toolchain's README.

## Syncing with upstream C47

1. Set `commit=` in `UPSTREAM` to upstream's newest master
   (`git ls-remote https://gitlab.com/rpncalculators/c43.git refs/heads/master`).
2. `python3 tools/sync_upstream.py`: if a patch no longer applies, rework it on the new code.
3. `python3 tools/build_host.py --mini-gmp`, run the key scripts; `fxsdk build-cg`;
   `python3 tools/test_bigendian.py --arch ppc`.
4. Commit (UPSTREAM, any patch changes, NEXT.md) and push: the push of UPSTREAM to main makes
   the release (below).

## Releasing

GitHub does it: `.github/workflows/release.yml` builds C47.g3a from main and publishes release
vX.Y.Z (the last tag's last number + 1; a pre-release below 1.0.0) with notes (C47's version,
the upstream commits since the previous release, size and SHA-256) whenever UPSTREAM changes
on main, or when run by hand (Actions, release, Run workflow; or the GitHub MCP tool that
triggers a workflow run). Its toolchain comes from fxprgm/cg-toolchain through the repository
secret CG_TOOLCHAIN_TOKEN, or is built from source and cached. Sessions never push tags (they
are refused). For a release of a change other than an upstream sync, run the workflow by hand
after pushing. Versions: the workflow takes the higher of the last tag + 1 (last number) and
the version in CMakeLists.txt, so for new features raise CMakeLists.txt to the next middle
number (0.2.0) before releasing.

## The website

`site/` is the website (https://fxprgm.github.io/c47-cg/): Markdown pages in `site/pages`
(listed in NAV in `tools/build_site.py`, whose docstring has the markup: keys written by
their R47 legend and shown as the CG50 key, screens, crops, the keyboard map, tips). Screens
come from key scripts in `site/shots/scripts`, run on the PC build by `tools/site_shots.py`
(never edited by hand; rerun after a C47 update and look at what changed). Build it with
`pip install -r site/requirements.txt` and `python3 tools/build_site.py` (into `build/site`);
`.github/workflows/pages.yml` publishes it on every push to the site. Every claim in a
tutorial comes from a screen of its key script, not from memory or the manual.

## The emulator

The add-in is run in the fx-CG50 emulator of hexbinoct/casio-cg50 (`emu_go/c47_probe_test.go`,
see that repo's RECON_NOTES.md cont.27): it needs a CG50 flash image (Casio's firmware), which
is never put in a public repo. The private repo **fxprgm/cg-flashfile** is meant for it.
