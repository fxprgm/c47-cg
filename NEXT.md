# What's next

The running list of pending work. Read it at the start of a session; update it when something
is done or found. Newest decisions at the top of each section.

## Waiting on the user

- **Issue #2 (dark screen on new fx-CG50s, OS 3.81)**: v0.1.7 is built with the fix (below); the
  user answers the reporter once it is out. Nobody has tried it on such a unit yet.
- **Issue #3 (MENU bounces back into C47 after 60+ minutes off)**: fixed in v0.1.8 (below).
  The user answers the reporter and asks them to try it after more than an hour off. If the
  user wants: send `docs/gint-osmenu-report.md` to gint (every gint add-in has the bug).
- **Faster screen updates (released with the 2026-12-12 upstream sync)**:
  try it on the calculator: digits, EXE, menus and graphs should
  feel quicker, and the screen must stay right after saving/loading files and MENU and back.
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
- **A graph after MENU and back** has a gap: the top of the curve, near the y axis, is missing
  (emulator, `tests/readme_graph.txt` then MENU, EXE; the same with C47 6fe9901b, so not from
  the 2026-12-27 sync). Find what clears those rows and redraw them.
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

- 2026-12-31: website screens remade on C47 419edab4: only fs-start changed (the version); the other 77 came out identical.
- 2026-12-31: synced with C47 upstream 419edab4 (32 commits: the unit conversion keys take a value that carries a unit and check the tag of an angle; printing: long numbers rounded to the paper, long complex numbers on two lines with the sign between the parts, the LCD print in two strips on the HP 82240 and of the screen a program drew; PAUSE no longer ignores the R47's down arrow; ALMA47 2.6.1 with data tables, MOON47 2.6.0, CHESS47 0.13.3); the three patches applied unchanged. PC build, key and layout scripts (only the version text changed), big-endian ppc (`-v le,be`: 94,793 tests, the same 1,874 width failures on both CPUs) and the emulator (start, keys, a graph, save, load, MENU and back, relaunch) all pass.
- 2026-12-31: website screens remade on C47 7b385c8d: only fs-start changed (the version); the other 77 came out identical.
- 2026-12-31: synced with C47 upstream 7b385c8d (19 commits: the PFX multipliers and CLENG set the prefix of a unit value (5 m with .k is 5 km); polar complex numbers show no false zeros in ALL and round right at a boundary; the alpha Misc menu rearranged and the card suit names put right; clearing S.CON also clears T47; three program files renamed to 8.3); the three patches applied unchanged. PC build, key and layout scripts (only the version text changed), big-endian ppc (`-v le,be`: 94,714 tests, the same 1,874 width failures on both CPUs) and the emulator (start, keys, a graph, save, load, MENU and back, relaunch) all pass.
- 2026-12-29: website screens remade on C47 d4808599: four changed. fs-start (the version); hu-conv,
  hu-exit2 and hu-done (the CONV menu: Time:, Force: and Press: are new, F&p: is gone, Energy:,
  Power:, Struct:, Ymmv:, Misc:, FFF+: and Chef: moved). Mass:, Temp:, Length:, Area:, Volume:,
  Angle: and Speed: kept their keys, and the menu's other two pages are still for calculating with
  units, so the text of the units how-to and of the first steps stays as it was (read against the
  new screens). The other 74 screens came out identical.
- 2026-12-29: synced with C47 upstream d4808599 (71 commits: CSOLVE, the complex root of a program; SOLVE no longer takes a pole for a root and copes with functions of a limited domain and constant ones; Bessel J and Y of negative, large and near-integer orders fixed; f' and f" at a small x; formula parser fixes; PUTK's stack overflow fixed; "Repack RAM: SAVEST RESET LOADST" when the free memory is in too many pieces, "RAM is full" on an endless recursion; programs in files of more than 32,767 blocks; CONV and UNITS menus rearranged). The big-endian patch reworked for a renamed loop index in the program loader; the other two applied unchanged. PC build, key and layout scripts (only the version text changed), big-endian ppc (`-v le,be`: 94,519 tests, the same 1,874 width failures on both CPUs) and the emulator (start, keys, a graph, save, load, MENU and back, relaunch) all pass. The two new width failures are screenshot hashes of new upstream tests (`csolve_cov.txt`, `graphs_cov.txt`); without the layout patch all 94,519 pass.
- 2026-12-27: synced with C47 upstream 85caeac6 (19 commits: D.MS angles too wide for the line keep their sign and degree digits, in the small font or with an exponent; the exponent limit RNG is 6144, not 6145; IRFRAC display searches each value once; ENTER's assignment can be cleared in user mode); the three patches applied unchanged. PC build, key and layout scripts (only the version text changed), big-endian ppc (`-v le,be`: 94,442 tests, the same 1,872 width failures on both CPUs) and the emulator (start, keys, a graph, save, load, MENU and back, relaunch) all pass. The one new width failure is a new upstream test (`drm_dms_time_cov.txt`, a 34-digit D.MS angle that fits 400 pixels but not 396); without the layout patch it passes.
- 2026-12-25: website screens remade on C47 6fe9901b: eight changed. fs-start (the version); hg-stored,
  hg-window0, hg-window and hg-exit2 (the GRFRHS key); hu-conv, hu-exit2 and hu-done (the arrows of
  the CONV menu, which now has pages for calculating with units). The graph how-to says what GRFRHS
  does (howto-graph-rhs.txt draws x^2 - 2 = 1 with it off and on) and the units how-to what the
  arrows mean (hu-conv2). The other 66 screens came out identical.
- 2026-12-25: synced with C47 upstream 6fe9901b (226 commits: unit algebra, values that carry a unit (123 f . m T), with the UNITS menus and commands and a new unit data type; ROUND, PFX and R-SORT fixes; the serial console answers sooner; test files run against a calculator over the serial link). The sync script also generates the new `unitTableIndices.h`. The layout and big-endian patches only needed new context lines, plus one fix in the layout patch: `clearRegisterLine` no longer clears the 4 rows above Z, Y and X, which at 32 px a line are the foot of the line above (it cut the underscore before a unit: 246._mT showed as 246. mT everywhere but in X). PC build, key and layout scripts (their screens unchanged by that fix), big-endian ppc (`-v le,be`: 94,434 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, a graph, a unit value, save, load, MENU and back, relaunch) all pass.
- 2026-12-23: synced with C47 upstream c3fb43f3 (37 commits: ln, e^x and x^y faster with tabulated factors; ←ENG and ENG→ on complex numbers no longer overflow, PFX display no longer changes the value, and the electrical commands refuse strings; VERS programmable; system flag allocation fixed; t47 --remote and the T47 flag over the serial console; astronomy and chess glyphs in the fonts; run-from-flash legacy code removed); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (`-v le,be`: 91,232 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, a graph, save, load, MENU and back, relaunch) all pass.
- 2026-12-21: synced with C47 upstream c7b04d8a (43 commits: Free42-compatible 42HMS+/-, 42DATE+, 42DDAYS and 42DOW; LastX semantics restored to the forty family's; a WOY week-number fix for years starting on a Sunday or Saturday; day names reused on the WDAY path; ALMA47 2.4.1 in one file for both models; the test suite resets the calculator before every test file; many manual fixes); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (`-v le,be`: 91,196 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, MENU, relaunch, load) all pass.
- 2026-12-19: synced with C47 upstream 2539c8ff (20 commits: restoring a state or backup.cfg bounds the item numbers and pending function a file supplies; long integers to decimal text with mpz_get_str and real34 coefficients converted in groups of 9 digits; CHESS47 0.10.2, MOON47 2.4.0, ALMA47 2.4.0 and new demo programs; a serialize_cov test file); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,141 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, load, MENU and back, relaunch) all pass.
- 2026-12-16: synced with C47 upstream 165950a3 (13 commits: histogram refitting, no menu shown while a program runs and a menu called up by hand in one; a FIN % fix for TIs; snap writes basename.REGS.TSV; WHO credits updated (still fits on 224 rows); the routine test suite runs nested_fast_cov instead of the 27 s nested_cov); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,135 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, load, MENU and back) all pass.
- 2026-12-14: synced with C47 upstream 5585a4bd (31 commits: a USB serial console on DMCP5 3.58 (S.CON, S.MOD, S.SEND, S.RCV; a USB entry in the I/O menu); HMS<>HR round-trip fixes; matrix dimensions outside 1..4095 refused, also from files; the equation grapher's left/right side flag and 101-point complex plots; NIM line width; decomposeReal divides at 75 digits; test-suite runner per file, tolerances as powers of ten); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,135 tests now, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, load, MENU and back) all pass.
- 2026-12-12: synced with C47 upstream 21a0dc4c (32 commits: faster and fixed F, lnbeta and hypergeometric distributions; PRTSNAP and PRTTEXT T47 commands and the GTK printer window; the WHO credits regenerated, one line longer; manual and RefDB47 docs). The layout patch reworked for WHO: on 224 rows whoStr1's lines are now 17 px apart (drawn from the last up) so that whoStr2's 17 lines fit from row 88; the other two patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,104 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, MENU and back, load) all pass. This release also carries the faster screen updates of 2026-12-11.
- 2026-12-11: **screen updates about twice as cheap.** A digit key cost 1.65 M instructions,
  most of it in `plat_flush` turning ~220 rows of C47's 1-bit screen into RGB565, ~19
  instructions a pixel, although C47 had changed only a few of them. Now `showRow` marks a
  row only when its bits differ from what is shown, and `plat_flush` converts 4 pixels per
  table lookup with 32-bit stores: a digit key is 0.8 M instructions. Found while checking
  it: during a file call (gint's world switch) the OS may draw its busy indicator straight
  on the display (top right), which the old full redraws hid; the view is now redrawn in
  full after every file call. Checked: the 106 screenshots of the key scripts are identical;
  in the emulator (hexbinoct/casio-cg50 `TestC47Speed`, `TestC47`, `TestC47Suspend`) the
  display matches the VRAM after every update and every frame (graph tutorial, MENU and back,
  70 minutes off, relaunch) is identical to the old build's. What is left of a digit key is
  mostly `bitblt24` (41%), which C47 calls for single pixels.

- 2026-12-11: synced with C47 upstream 0c6bf0c4 (5 commits: %HPR, %AER and %MG financial functions from FIN-12C; KEYSET no longer overwrites shift keys; ASN refresh and long top-row label spacing in the GTK simulator); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,092 tests now, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, MENU and back, load) all pass.
- 2026-12-09: synced with C47 upstream 4427c5c2 (12 commits: the solver and the equation editor report a syntax error in a formula, on ENTER too; implied multiplication with parentheses, (x+y)(a+b) and 2(x+y); manual and pgemu changes); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,050 tests now, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, MENU and back, load) all pass.
- 2026-12-05: synced with C47 upstream 397f53ac (3 commits, all documentation: redline utilities, longtable caption note, application notes list); the three patches applied unchanged. PC build, key and layout scripts, big-endian ppc (91,045 tests, the same 1,871 width failures on both CPUs) and the emulator (start, keys, save, load, MENU and back) all pass.
- **2026-12-04: issue #3 fixed, v0.1.8 (MENU flashed the main menu and came back to C47 after more than
  an hour off).** After 60 minutes off the OS goes into a deep standby (R-standby); waking from
  it, it restarts itself (C47 starts afresh, "Backup restored") and sets a resume flag
  (0xFD8018D8, the same on 3.60 and 3.80) that only its own key wait clears; while it is set the
  main menu relaunches the running add-in instead of showing itself. gint never runs the OS's
  key wait, so `plat_os_menu` now calls syscall 0x1834 (the OS's short key wait, at most half a
  second, which first finishes that resume) in the OS's world before gint's menu call. In the
  emulator (hexbinoct/casio-cg50 `TestC47Suspend`, RECON_NOTES cont.28-29): after 70 minutes off,
  MENU stays in the main menu, EXE on C47 comes back with its stack, MENU works again; the old
  build bounces back, on 3.60, on the 3.80.1 stand-in and on **OS 3.81** (the reporter's OS,
  fxprgm/cg-flashfile `casio/cg50/os_3.81/`; syscall 0x1834 has the same code there and clears
  the same flag). 5 minutes off, MENU and back, off and
  on, relaunch: unchanged. Not checked on the 3.80.0 stand-in: there the OS stops at C47's launch
  with or without the fix (its app table holds a bad name pointer for C47's slot, the 36th icon
  of that dump; the 35th launches). Draft for gint: `docs/gint-osmenu-report.md`.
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
- Big-endian: `python3 tools/test_bigendian.py --arch ppc` (only the known 1,874 width
  failures, on both CPUs alike).
- Emulator: hexbinoct/casio-cg50, `emu_go/c47_probe_test.go` (needs a CG50 flash image).
