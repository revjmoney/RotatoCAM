# Posts

Small files that tell RotatoCAM how to write for one control. RotatoCAM already includes these. Use
the files here as a starting point for your own machine.

1. Copy one into RotatoCAM's `posts` folder (Windows: `%USERPROFILE%\.rotatocam\posts`, Linux:
   `~/.rotatocam/posts`).
2. Change `controller_key` and `display_name` so yours is easy to spot.
3. Restart RotatoCAM. It appears in the Controller list marked `(custom)`.

| Post | For |
|---|---|
| [centroid.py](centroid.py) | Centroid (Acorn / Oak) |
| [fluidnc.py](fluidnc.py) | FluidNC |
| [genmitsu.py](genmitsu.py) | Genmitsu (4040-PRO / 3030 PROVer MAX) |
| [grblhal.py](grblhal.py) | grblHAL |
| [mach.py](mach.py) | Mach3 / Mach4 |
| [makera_carvera.py](makera_carvera.py) | Makera Carvera (C1 / Air / Z1) |
| [masso.py](masso.py) | MASSO |

The Carvera post was contributed by Johannes S. Frank (ExaltedRaddix). The FluidNC post was
prototyped by a FluidNC customer. Both are shared with permission.

> **EXPERIMENTAL.** Post files run as code when RotatoCAM starts, so only add ones you trust. Read the
> finished program, simulate, and air-cut first. AS-IS, no warranty.
