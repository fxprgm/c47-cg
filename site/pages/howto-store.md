# How to store and recall values

C47 has numbered registers to keep values in while you calculate: **STO** stores the number
in X, **RCL** brings it back. This page keeps a price, 42.50, in register 01.

## Store a value

1. Type [[4]] [[2]] [[.]] [[5]], then press [[STO]]. C47 asks where: **STO __** at the top
   left.

   ![](screen:hs-sto)

2. Type [[0]] [[1]]: register 01. C47 shows **R01:** next to the value it stored. The value
   stays in X: storing doesn't take it off the stack.

   ![](screen:hs-sto01@top)

## Recall it

1. Do some other work: 100 ÷ 3, for example ([[1]] [[0]] [[0]] [[ENTER]] [[3]] [[÷]]).
   Then press [[RCL]]: **RCL __**.

   ![](screen:hs-rcl)

2. Type [[0]] [[1]]. The 42.5 from register 01 comes back into X; the 33.333… moves up to Y.

   ![](screen:hs-rcl01@top)

## Add to a register

1. Type [[5]], then press [[STO]] [[+]]: the prompt becomes **STO+ __**.

   ![](screen:hs-stoplus)

2. Type [[0]] [[1]]. Register 01 is now 42.5 + 5 = 47.5. The stack doesn't show it; the next
   step does.

## Look at a register (VIEW)

1. Press [[f VIEW]] (SHIFT then 0), then [[0]] [[1]]. The register's value is shown at the top
   of the screen, without putting it on the stack: **R01= 47.5**.

   ![](screen:hs-view01@top)

2. [[STO]] [[×]] multiplies a register the same way: [[EXIT]], then [[2]] [[STO]] [[×]]
   [[0]] [[1]], then [[f VIEW]] [[0]] [[1]]: 47.5 × 2 = 95.

   ![](screen:hs-view95@top)

## Clear the registers

1. [[EXIT]], then [[g CLR]] (ALPHA then DEL) and [[f F6]] (**CLREGS**). C47 asks
   **Clear registers?**: press [[F2]] (**YES**).

   ![](screen:hs-clregs)

2. [[f VIEW]] [[0]] [[1]]: register 01 is back to 0. The stack is untouched.

   ![](screen:hs-view0)

::: tip
To clear only the stack, use **CLSTK** in the same menu ([[F6]]), as in
[First steps](first-steps.html).
:::
