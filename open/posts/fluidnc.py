# SPDX-License-Identifier: MIT
"""FluidNC post for RotatoCAM.

Prototyped by a FluidNC customer and shared with permission. Rapids raise Z before travelling and
lower it last. Set the rotary letter to match your config file.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class FluidNCPost(Post):
    controller_key = "open_fluidnc"
    display_name = "FluidNC, open shop"

    def post(self, toolpath, options):
        return render(toolpath, options, options.rotary_letter, "FluidNC",
                      end_code="M30", wrap_percent=False, comment_style="semicolon", z_first_rapids=True)

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, options.rotary_letter, "FluidNC",
                              end_code="M30", wrap_percent=False, comment_style="semicolon", z_first_rapids=True)
