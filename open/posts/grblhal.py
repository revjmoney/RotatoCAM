# SPDX-License-Identifier: MIT
"""grblHAL post for RotatoCAM.

Set the rotary letter to match your board.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class GrblHALPost(Post):
    controller_key = "open_grblhal"
    display_name = "grblHAL, open shop"

    def post(self, toolpath, options):
        return render(toolpath, options, options.rotary_letter, "grblHAL",
                      end_code="M30", wrap_percent=False, comment_style="semicolon")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, options.rotary_letter, "grblHAL",
                              end_code="M30", wrap_percent=False, comment_style="semicolon")
