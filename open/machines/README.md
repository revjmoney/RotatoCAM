# Machine profiles

One small JSON file per machine. Read the values and type them into **Settings** in RotatoCAM. A
profile is a starting point: your own measurements always win.

| Field | Meaning |
|---|---|
| `controller` | The entry to pick in the Controller list |
| `rotary_letter` | The word your rotary answers to (A, B or C). `null` means no rotary |
| `rotary_along` | The machine axis your chuck's centerline runs along |
| `x_travel_mm`, `y_travel_mm`, `z_travel_mm` | Low and high limits, when known |
| `max_feed_mm_min` | Fastest linear feed, when published |
| `evidence` | `experimental`, or `machine-tested` with a note saying what was cut |

> **EXPERIMENTAL.** CNC machines are dangerous. Nothing here is a finished setup. Verify every
> number against your own machine, simulate, and air-cut first. AS-IS, no warranty.
