# gint_osmenu() bounces back into the add-in after the OS's deep standby (fx-CG50)

(Draft of an issue for gint, https://git.planet-casio.com/Lephenixnoir/gint)

**What happens.** A gint add-in is running; the user switches the calculator off (SHIFT+AC/ON)
and leaves it off for more than an hour, then switches it on and the add-in is back. From
then on, `gint_osmenu()` shows the MAIN MENU for a fraction of a second and returns to the
add-in, every time; only the RESTART button gets out. After a shorter time off it works.
Reported on a real fx-CG50 with OS 3.81 (fxprgm/c47-cg issue #3); reproduced in an emulator
with OS 3.60, 3.80.1 and 3.81. It is not specific to one add-in.

**Why (OS 3.60 addresses; the same IL RAM addresses on 3.80 and 3.81).** After 60 minutes off, the OS
moves from its power-off sleep to R-standby. Waking from it, it restarts itself (a warm
restart that relaunches the running add-in from scratch) and sets the word at IL RAM
0xFD8018D8 to 1. While that word is 1 (and 0xFD8018D4 holds 0xCA02), the MAIN MENU function
(the one `find_os_menu_function()` finds through %1e58) does not show the menu: it relaunches
the app whose number is at 0xFD8018DC, the add-in itself, which is already running, so the
menu returns at once. The word is cleared only by syscall **%1834**, which the OS's own key
wait (GetKeyWait, %12bf) calls on every pass: built-in apps and GetKey add-ins clear it at
their first key wait. A gint add-in never runs the OS's key wait, so it stays 1 for good.

**%1834** is the OS's short wait for a key: if the flag above is set, it finishes the resume
(and clears it); then it reads the keyboard and, with no key down, sleeps until the next
interrupt, with the RTC's periodic interrupt set to 1/2 s, so it returns within half a second.
It takes no arguments. Its code is the same on 3.60, 3.80 and 3.81.

**Fix (as in c47-cg's `src/plat_gint.c`).** Call %1834 once in the OS's world before the
menu, e.g. at the start of `gint_osmenu_native()`:

```c
void __os_keywait_step(void);   /* syscall %1834 */

void gint_osmenu_native(void)
{
	__os_keywait_step();
	__ClearKeyBuffer();
	...
```

Tested in the emulator (OS 3.60, 3.80.1 and 3.81): after 70 minutes off, MENU opens the MAIN MENU
and stays; EXE on the add-in's icon comes back into it, and MENU works again; after 5 minutes
off, and without switching off, nothing changes.
