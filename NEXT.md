# What's next

The running list of pending work. Read it at the start of a session; update it when something
is done or found. Newest decisions at the top of each section.

## Waiting on the user

- **Issue #2 (dark screen on new fx-CG50s, OS 3.81)**: v0.1.7 is built with the fix (below); the
  user answers the reporter once it is out. Nobody has tried it on such a unit yet.
- **Try the latest build on the real calculator**: start, keys, speed of heavy work (solver,
  integration, big factorials), MENU and back, SHIFT+AC/ON off and on, manual save/load
  (I/O menu: g then 0, SAVEST / LOADST).
- **◀ and ▶**: unused so far; decide what they should do (e.g. UNDO, or a second ▲▼).
- **CG_TOOLCHAIN_TOKEN**: the release workflow doesn't see it yet (runs 3 and 4 took the
  no-token branch); it must be a repository secret of fxprgm/c47-cg (Settings, Secrets and
  variables, Actions), not of cg-toolchain, an environment or Codespaces/Dependabot. Until
  then the workflow uses the toolchain GitHub cached in run 4 (kept 7 days after its last
  use; a cold cache means an hour's build from source).
- **Report the fxlibc strchr bug** to fxlibc (Planet Casio's forge,
  `Vhex-Kernel-Core/fxlibc`): draft in `docs/fxlibc-strchr-report.md`.

## To do

- **Issue #3 (MENU bounces back into C47 after 60+ minutes off)**: reproduced in the emulator
  (OS 3.60) and the cause found, not fixed yet. After an hour off the OS goes into a deep standby
  (R-standby); waking from it, it restarts itself (C47 starts afresh, "Backup restored") and
  leaves a resume flag set (0xFD8018D8 on 3.60) that only the OS's own key wait clears. gint
  never runs it, so every MENU through `gint_osmenu()` relaunches the running app and comes
  straight back. Fix to try in `plat_os_menu` (`src/plat_gint.c`): let the OS run its key wait
  once before the menu (gint's old osmenu way, `__PutKeyCode` MENU on a timer + `__GetKeyWait`;
  or syscall 0x1834), not a write to the OS's private address. All addresses, the emulator fixes
  that made it reproducible and the probe (`emu_go/c47_suspend_probe_test.go`, `TestC47Suspend`,
  ~15 s for 70 minutes off) are in hexbinoct/casio-cg50 RECON_NOTES.md, cont.28. Then check the
  3.80 stand-ins (fxprgm/cg-flashfile) and answer the reporter.

- **test_bigendian.py's control variants** (be-noswap, be-litend) now each hang in chunk 07 until
  the 3,600 s per-chunk timeout, so the default run takes over two hours; the real comparison is
  `-v le,be` (5 minutes). Lower the controls' timeout or make le,be the default.

- **The website**: more tutorials (complex numbers, the solver, graphs, programs, saving and
  loading files, units and constants, statistics), each with its key script; the user wants
  CG50 keys next to the R47's, screens whole or cropped.

- **Upstream sync**: a scheduled cloud task checks every second day at 02:23 UTC whether C47's
  master moved; only then does it sync, test and push (or leave a `sync-<date>` branch if
  something broke), and the user gets its report. The push of UPSTREAM makes GitHub build
  and publish the release (.github/workflows/release.yml).
  By hand: CLAUDE.md "Syncing with upstream C47".
- **Country settings and the stack**: after DISP's EUROP (decimal comma), X shows 1 234,5 but a
  number pushed up to Y still shows 1 234.5, and the stack typed before keeps its points even
  after leaving the menu (PC build, C47 3a53f7e1). The layout patch doesn't touch this; check
  in C47's own simulator and report upstream if it is theirs. Then a how-to on it.
- **More how-tos**: angles (DEG/RAD, the TRG menu), statistics, the solver, a first program,
  complex numbers, saving and loading.
- **SNAP** (screenshots): `create_screenshot` in `src/dmcp_sys.c` saves nothing; write a 1-bit
  BMP of the 396x224 view to `\C47\SCREENS` as the R47 does.
- **Battery** in the status bar: `get_vbat` returns a fixed 3.3 V; read the CG50's battery
  (gint has no driver; the OS keeps a value).
- **Auto power off**: 10 minutes fixed in `src/dmcp_sys.c`; follow the OS's setting.
- **4 pixels narrower than the R47**: some numbers that just fit at 400 px go to scientific
  notation at 396 (1,856 upstream tests in `drm_longint_cov.txt`). Look for a smaller fix
  than the layout patch has (e.g. the digit-group gaps).
- **The big-endian fixes upstream** (`patches/0002-big-endian-byte-order.patch`) as a merge
  request to C47, if the user wants: their `AGENTS.md` sets strict rules (style, wording,
  simulator proof, commit history).

## Done (newest first)

- **2026-12-03: gint's new-display fix (issue #2).** fx-CG50s sold with OS 3.81 (diagnostic DateA
  2025.0304.1404) have a new display controller; on them gint 2.11.0's r61524 driver set the
  window with the old registers and the add-in showed a dark screen. gint fixed it on its dev
  branch, commit 2700096 (`r61524_start_frame` reads register 0xDA and, for 50 or 82, sets the
  window with 0x2A/0x2B/0x2C); we use gint 2.11.0 + that commit only. fxprgm/cg-toolchain's
  archive was rebuilt so (its workflow patch-gint.yml), and `tools/setup_env.py` rebuilds gint
  with it whenever the installed one lacks it (the release workflow's cached toolchain, until
  CG_TOOLCHAIN_TOKEN works). In the emulator (old panel: register 0xDA reads 0) the add-in reads
  the ID once and draws as before. v0.1.6 (the 12-03 upstream sync) was built before this.
- 2026-12-03: synced with C47 upstream d03cdbc5 (1 commit: XEQ assigned to a key in user
  mode stays alpha instead of losing its function); the three patches applied unchanged. PC
  build, key and layout scripts, big-endian ppc (91,045 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, MENU and
  back, load) all pass.

- 2026-12-01: synced with C47 upstream 3a53f7e1 (55 commits, mostly manual fonts and glyphs;
  READP and DELP programmable, IMPORTr in programs, a bounded UTF-8 encode, SHOW and UNDO
  status-bar fixes; error 35 now reads "Cannot read file", so the first-steps page and its
  screens changed); the three patches applied unchanged. PC build, key and layout scripts,
  big-endian ppc (91,045 tests, the same 1,871 width failures on both CPUs) and the emulator
  (start, keys, MENU and back, save, load) all pass.
- 2026-12-01: website: the menu on the left (sections; a Menu drop-down on phones); the
  first how-tos, "Choose the decimals", "Store and recall values", "Convert units" and
  "Graph a function" (the equation editor, its letters on the CG50, the
  window, the plot menu); the keyboard print down to two thirds of a page (A4 or Letter).
- 2026-12-01: keyboard page: a print version (light keys, one A4 page, large f/g legends and
  labels, a Print button), the R47 names larger, and the R47/CG50 side-by-side figure (tools/keymap_figure.py) below.
- 2026-12-01: the website (site/, tools/build_site.py, tools/site_shots.py, pages workflow):
  home, the keyboard map (CG50 keys with the R47 keys and their f/g functions, from
  C47's RefDB47 keyboard table via fxprgm/c47-manual), "First steps".
- 2026-11-29: synced with C47 upstream 55ad111a (17 commits: XFN's XSD and XSHOW, buffer bounds
  in figlabel and the GTK file paths, an AIM input fix, KEYS.R, DMCP5 3.58); the three patches
  applied unchanged. PC build, key and layout scripts, big-endian ppc (91,043 tests now, the same
  1,871 width failures on both CPUs) and the emulator (start, keys, save, load, MENU and back)
  all pass.
- 2026-11-27: README: "complete C47 firmware" up front, "Not done yet" became "Limitations"
  (a Reddit reader took the old wording to mean the port was half done).
- 2026-11-27: synced with C47 upstream cf13596e (21 commits: restore and export hardening,
  matrix allocation bound, Raspberry on-screen keyboard, --ff option); the big-endian patch reworked
  for the base check upstream added to short integer literals. PC build, key and layout scripts,
  big-endian ppc (1,871 width failures on both CPUs, as before) and the emulator (start, keys,
  save, load, MENU and back) all pass.
- 2026-11-26: `tools/setup_env.py` builds xlsxio with CMake 4 (GitHub's ubuntu-latest has 4.2,
  which refuses xlsxio's `cmake_minimum_required` below 3.5): the release workflow's
  set-up step would have failed the same way on a runner without the cached toolchain.
- 2026-11-26: the PC build's `lcd FILE` writes C47's whole 400x240 screen as a 1-bit PBM, as the
  R47 shows it: fxprgm/c47-manual builds this PC build without the layout patch as its
  screenshot engine (its shots/engine.py).
- 2026-11-26: OFF (f+EXIT) then AC/ON switched the calculator off again at once, or froze it
  with a key waiting (reported by a user on OS 3.81): waking from off, sys_sleep now clears
  STAT_SUSPENDED too, as DMCP does, so C47 runs its wake-up. Checked in the emulator, two
  off/on cycles. v0.1.2.
- 2026-11-24: v0.1.1 (the month was shown one too high: gint's rtc month is 1..12) published
  by the workflow in 6 minutes, without building the toolchain; README screenshots from the
  emulator (docs/images, tests/readme_*.txt, tests/emu_keys.py); C47 on the fxprgm intro page
  (fxprgm/.github, pasted by the user: sessions can't push there).
- 2026-11-24: v0.1.0 (pre-release) published by the release workflow, built on GitHub from
  main; the toolchain built from source there and cached (run 1 failed on a GNU mirror with
  an expired certificate: the sources now come from ftp.gnu.org).
- 2026-11-24: the CG50 toolchain prebuilt in the private repo fxprgm/cg-toolchain, restored
  by `tools/setup_env.py` (checked: same C47.g3a as with the source-built toolchain);
  NEXT.md and CLAUDE.md; releases built and published by GitHub Actions
  (.github/workflows/release.yml); the emulator's flash image in the private repo
  fxprgm/cg-flashfile.
- 2026-11-23: DMCP's file browser and dialogs (`src/dmcp_ui.c`); fxlibc's strchr replaced;
  redraw after MENU and back; first run in the emulator on the real OS; display DMA bands
  aligned to 4 rows; big-endian test of upstream's suite; 396x224 layout; first build.

## How to test (see README)

- PC: `python tools/build_host.py --mini-gmp`, then `build/c47cg_host_mini tests/<script>.txt`.
- Big-endian: `python3 tools/test_bigendian.py --arch ppc` (only the known 1,871 width
  failures, on both CPUs alike).
- Emulator: hexbinoct/casio-cg50, `emu_go/c47_probe_test.go` (needs a CG50 flash image).
