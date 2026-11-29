# Controller sheets

Public facts about each control, for choosing the right one and for anyone writing a custom post.

| Pick this | Control | Rotary letter | Comments | Program end | Know before you cut |
|---|---|---|---|---|---|
| `grbl` | Stock GRBL 1.1 | No | Semicolon | M30 | 3-axis only. |
| `grblhal` | grblHAL | Set on your board | Semicolon | M30 | Supports G93 inverse-time feed. Rotary letter comes from your build. |
| `genmitsu` | Genmitsu Grbl V2.0 | A only | Semicolon | M30 | The 4040-PRO and 3030 PROVer MAX rotary kit. Not the same as stock GRBL. |
| `linuxcnc` | LinuxCNC | Set in the INI | Parentheses | M2 or M30 | Supports G93. Programs are usually saved as .ngc. |
| `mach3 / mach4` | Mach3 / Mach4 | Set in the profile | Best left out | M30 | Some Mach3 installs refuse to load a file that contains comments. |
| `centroid` | Centroid Acorn / Oak | Set in the control | Parentheses | M30 | Supports G93. |
| `masso` | MASSO G2 / G3 | Commonly A | Parentheses | M30 | Tool length comes from the MASSO tool table. |
| `rosettacnc` | RosettaCNC | Set in the control | Parentheses | M30 | RTCP must be off for RotatoCAM programs. F has to be given again after G93 or G94. |
| `hc204a` | HC-204A | A, mounted along Y | Check the manual | M30 | No G93/G94, no G20/G21, no M06/M00 in its documented list. Metric only. |

**Writing your own post.** Start from one in [posts](../posts). RotatoCAM loads custom posts from its `posts` folder. Open that folder on
your computer and read the `README.txt` the app puts there. Files in it run as code when the app
starts, so only add posts you trust.

Found something wrong, or have a control that is missing? Open an issue with the manual page or the
message your machine showed.

> **EXPERIMENTAL.** CNC machines are dangerous. Nothing here is a finished setup. Verify every
> number against your own machine, simulate, and air-cut first. AS-IS, no warranty.
