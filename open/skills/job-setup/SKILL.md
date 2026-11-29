---
name: job-setup
description: Gather a complete, honest CNC job setup from the user before generating a program with RotatoCAM. Use when someone asks to machine a part.
---

# Job setup

Ask for what is missing. Never invent a machine limit, a feed, a hold or a measurement. A guess
written down looks exactly like a measurement to the next person who reads it.

## Find out

1. **Part.** File, units, size, and which way its long axis runs. What must be accurate, and what only
   has to look right?
2. **Machine.** Controller, rotary letter, which axis the rotary runs along, which way the part sticks
   out from the chuck, and travels if they were measured.
3. **Stock.** Material, shape, size, and where it starts relative to the chuck face.
4. **Holding.** Chuck, tailstock or fixture, how much is gripped, and how far the tool and nut stay
   from the jaws.
5. **Tools.** Type, diameter, flute length, flutes and stickout for each one actually on hand.
6. **Feeds and speeds.** From the user or the cutter maker. Say where each number came from.

## Then

- Read back the whole setup and let the user correct it.
- Ask RotatoCAM what it supports before choosing anything. Use only what it lists.
- Rough first, then finish. Match the finishing cutter to the smallest detail on the part.
- Report every warning in full. Do not soften one.
- Call the result a draft. It is never machine-ready until a person has proved it out.
