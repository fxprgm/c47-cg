# How to choose the number of decimals

C47 works with 34 digits and shows as many of them as fit. The **DISP** menu chooses how
numbers are shown: a fixed number of decimals, scientific or engineering notation, or all the
digits. It only changes what you see: the number keeps all its digits.

## All the digits

1. Type [[2]] and press [[√x]]: √2, with all the digits that fit on the line.

   ![](screen:hd-sqrt@x)

2. Press [[f DISP]] (SHIFT then (−)). The DISP menu opens. Its bottom row has the display
   modes **FIX**, **SCI**, **ENG**, **PFX**, **SIG** and **ALL**; the dot shows the one in use,
   **ALL** with 3.

   ![](screen:hd-disp@x)

## A fixed number of decimals (FIX)

1. Press [[F1]] (**FIX**). C47 asks how many decimals: **FIX __** at the top left.

   ![](screen:hd-fix-prompt)

2. Type [[0]] [[4]]: four decimals. √2 shows as 1.414 2, and the dot moves to **FIX** (with
   4).

   ![](screen:hd-fix4@x)

3. Two decimals: [[F1]] [[0]] [[2]]. √2 shows as 1.41.

   ![](screen:hd-fix2@x)

::: tip
The prompt has room for two digits: type 0 first for fewer than ten decimals (04, 02), as
above.
:::

## Scientific and engineering notation (SCI, ENG)

1. Type [[1]] [[2]] [[3]] [[4]] [[5]] [[6]] [[.]] [[7]] [[8]] [[9]], then [[F2]] [[0]] [[3]]
   (**SCI** with 3 decimals): 1.235×10⁵.

   ![](screen:hd-sci3@x)

2. [[F3]] [[0]] [[3]] (**ENG**): the power of ten is a multiple of three, as in kilo, mega,
   milli: 123.5×10³.

   ![](screen:hd-eng3@x)

## Whole numbers stay whole

Type [[1]] [[2]] [[3]] [[4]] [[5]] [[6]] [[7]] [[8]], without a decimal point, and press
[[F2]] [[0]] [[3]] again. The mode is **SCI** with 3, yet 12 345 678 is shown whole: a
number typed without a decimal point is an exact integer in C47, and the display modes are
for decimal numbers. Above it, 123 456.789 is still in SCI.

![](screen:hd-int)

## Back to all the digits

1. Press [[F6]] [[0]] [[3]] (**ALL** with 3, the setting C47 starts with). Every digit of √2
   is back: the display modes never changed the number.

   ![](screen:hd-all)

2. Press [[EXIT]] to close the menu.

   ![](screen:hd-done@top)
