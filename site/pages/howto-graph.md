# How to graph a function

This page draws **y = x² − 2** from −3 to 3. You type the function once in the equation
editor, set the window, and draw it. The same steps work for any function of x.

## Type the function

1. Press [[f EQN]] to open the EQN menu, the list of your equations. At first it is empty and
   only offers **NEW**.

   ![](screen:hg-eqn@menu)

2. Press [[F1]] (**NEW**). The equation editor opens: you type on the line above the menu.
   The softkeys are the editor's tools: [[F2]] is ×, [[F3]] is ^ and [[F4]] is √. With
   [[cg SHIFT]] first you get the top row: **NUM** ([[f F2]]) and the brackets ( and )
   ([[f F5]] and [[f F6]]).

   ![](screen:hg-editor@0,150,396,224)

3. Type the letter x with [[a x]], then [[F3]] for ^.

   ![](screen:hg-xpow@0,150,396,224)

   ::: tip
   Letters are where the R47 has them, not where the CG50 prints its red letters. A to J
   match the CG50's red letters (x²'s key is A, ( is I); from K on they don't: x is on
   [[3]]. The list is below.
   :::

4. The keys type letters in the editor; for numbers, switch **NUM** on with [[f F2]] (its
   box gets a tick). Now type [[2]] [[−]] [[2]].

   ![](screen:hg-typed@0,150,396,224)

5. Press [[ENTER]]. The editor closes and the EQN menu shows your equation. Its softkeys now
   work on it: **EDIT**, the derivatives **f″** and **f′**, the integral **∫f**, **Solve**,
   and **Graph** with [[cg SHIFT]]. The box next to it, **GRFRHS**, only matters for an
   equation with an = sign: ticked, it graphs the right side instead of the left. Leave it
   empty here.

   ![](screen:hg-stored@0,152,396,224)

## Set the window and draw

1. Press [[f F6]] (**Graph**). The graph menu opens.

   ![](screen:hg-graphmenu@0,152,396,224)

2. Press [[F5]] (**Graphs**). Its first four softkeys hold the window: **↓X** and **↑X** are
   the left and right edges, **↓Y** and **↑Y** the bottom and top. Each one takes the number
   you have just typed. For x from −3 to 3 and y from −3 to 8, type
   [[3]] [[CHS]] [[F1]], [[3]] [[F2]], [[3]] [[CHS]] [[F3]], [[8]] [[F4]].
   The softkeys show the new values; the numbers you typed stay on the stack.

   ![](screen:hg-window)

3. Press [[F5]] (**Draw**). After a few seconds you get the graph: the curve crosses the
   x axis twice, at x = ±√2. Top left, the scale: a tick every 0.2 on the x axis and every
   0.5 on the y axis. Below that are the corners of the window: (−3;−3) bottom left and
   (2.91;8) top right.

   ![](screen:hg-plot)

The plot's own menu sits at the bottom left, in three rows of two softkeys: [[F1]] and [[F2]]
work the bottom row, [[cg SHIFT]] [[F1]]/[[F2]] the middle row and [[cg ALPHA]] [[F1]]/[[F2]]
the top row. [[↑]] and [[↓]] go through its pages.

## Draw a plain line

The small boxes on the curve mark the points C47 computed. To draw just the line:

1. Press [[↓]] [[↓]]: the third page has the line styles, with **LINE** and **BOX** both
   ticked.

   ![](screen:hg-plot-p3)

2. Press [[f F2]] (**BOX**) to untick it. The graph is drawn again, as a plain line.

   ![](screen:hg-plot-line)

## Back to the calculator

Press [[EXIT]] twice: once back to the graph menu, then back to the EQN menu, where your
equation stays for next time. To try another window, open **Graph** again ([[f F6]]), then
**Graphs** ([[F5]]), and change the edges.

![](screen:hg-exit2)

## Letters in the equation editor

C47 puts the letters on the keys as the R47 does. On the CG50:

| Letters | CG50 keys |
|---|---|
| a b c d e f | [[a a]] [[a b]] [[a c]] [[a d]] [[a e]] [[a f]] |
| g h i j | [[a g]] [[a h]] [[a i]] [[a j]] |
| k l m | [[a k]] [[a l]] [[a m]] |
| n o p q | [[a n]] [[a o]] [[a p]] [[a q]] |
| r s t u | [[a r]] [[a s]] [[a t]] [[a u]] |
| v w x y | [[a v]] [[a w]] [[a x]] [[a y]] |
| z | [[a z]] |

![All 26 letters, typed in this order.](screen:hl-n-z@0,150,396,224)

For capitals, switch **CAPS** on with [[f F1]]:

![A B C after CAPS.](screen:hl-caps@0,150,396,224)

Functions such as sin are typed as their letters: **sin(x)** is
[[a s]] [[a i]] [[a n]] [[f F5]] [[a x]] [[f F6]].

![](screen:hl-sin@0,150,396,224)

[[EXIT]] leaves the editor without keeping what you typed.

For sin, cos and tan in radians, set the angle mode first: [[g TRG]] [[F2]] (**RAD**). The
graph on the [home page](index.html), sin(2x)·e^(−x/4), was drawn that way.
