# First steps

This page takes you from starting C47 to your first calculations, the shift keys, the menus and
clearing things. Each screen is what the CG50 shows after the keys of that step.

## Start C47

1. Press [[cg MENU]] and open **C47**. The first time, you see the start message:

   ![](screen:fs-start)

2. Press [[EXIT]]. The first time, C47 tells you it found no saved state ("No backup data
   found"); from then on it starts where you left it.

   ![](screen:fs-empty)

The screen has three parts: the **status bar** at the top (date, angle mode and other
settings), the **stack** in the middle, and the **softkey labels** at the bottom, for the
keys F1 to F6.

## The stack and RPN

C47 is an RPN calculator: you enter the numbers first, then the operation. The numbers go on
the **stack**; you see four of its registers, X at the bottom, then Y, Z and T above it.
Operations take their numbers from the bottom of the stack and put the result in X.

**2 + 3:**

1. Type [[2]]. The number appears at the bottom while you type it.

   ![](screen:fs-2@stack)

2. Press [[ENTER]]. That ends the number: 2 is now in X.

   ![](screen:fs-2-enter@stack)

3. Type [[3]]. The new number is typed below the 2, which moves up to Y.

   ![](screen:fs-3@stack)

4. Press [[+]]. Y + X: 5.

   ![](screen:fs-5@stack)

**(4 + 6) × 7:** type [[4]] [[ENTER]] [[6]] [[+]] — that is 10 — then [[7]] [[×]]. No
brackets needed: each operation works on what is already there.

![The result, 70, with the 5 from before above it.](screen:fs-chain@stack)

::: tip
C47 starts in its "eRPN" mode: [[ENTER]] ends a number without copying it upwards, as above.
On HP calculators ENTER copies X into Y.
:::

## The shift keys

Most keys have two more functions, printed in orange (f) and blue (g) on the R47 and shown on
the [keyboard map](keyboard.html). Press [[f]] or [[g]], then the key.

**5!:** type [[5]], then [[f x!]]: SHIFT then ln, because x! is the orange function of the
R47's 1/x key, which is `ln` on the CG50.

![5! = 120.](screen:fs-fact@stack)

## Fixing typing mistakes

[[←]] deletes the last digit while you type. Typing 1 2 3, then [[←]]:

![While typing: 123.](screen:fs-typing@stack)

![After ←: 12.](screen:fs-bsp@stack)

When you are not typing, [[←]] clears X.

## Menus

Many functions are in menus that open on the softkeys. A menu shows up to three rows of labels
above the keys F1 to F6: [[F1]] … [[F6]] use the bottom row, [[f]] then F1 … F6 the middle row,
[[g]] then F1 … F6 the top row. [[EXIT]] closes the menu.

[[f DISP]], for example, opens the display settings:

![The DISP menu: FIX, SCI, ENG, ALL at the bottom, more in the rows above.](screen:fs-menu-disp)

## Clearing the stack

[[g CLR]] opens the clear menu; [[F6]], [[s CLSTK]], clears the whole stack. [[EXIT]] closes the
menu.

![The CLR menu.](screen:fs-menu-clr@menu)

![The stack, cleared.](screen:fs-cleared@stack)

## Leaving C47

- [[cg MENU]] goes to the Casio main menu. C47 saves its state first; open C47 again and you
  are back where you were.
- [[f OFF]] switches the calculator off (C47's OFF), and so does [[cg SHIFT]] [[cg AC/ON]].
  Press [[cg AC/ON]] to switch it on again: C47 is as you left it.
