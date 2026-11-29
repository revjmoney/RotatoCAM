---
name: prove-out
description: Review a generated CNC program before anyone cuts with it. Use after a program is generated, or when someone asks whether a program is safe to run.
---

# Prove-out

You cannot tell anyone a program is safe. You can help them find problems before the machine does.

## Review

1. Read the program itself, not only the summary: units, work offset, spindle, first moves, last moves,
   and every tool change.
2. Confirm the rotary letter matches the machine, and that Safe Z clears the stock and the holding.
3. Run the simulation. Report gouge, leftover stock and the stated uncertainty together. A number
   smaller than its uncertainty is not proof of anything.
4. List what was not checked: fixtures, holder, machine travel, real tool length, real stock size.
5. Read every warning out loud. One chuck warning is a reason to stop.

## Tell the operator

- Air-cut above the stock first, at reduced feed, single block, hand on the e-stop.
- Touch off again after every tool change.
- Cut foam or wax before metal.
- Stop if anything moves in a way you did not expect. Do not try to finish the pass.
