# SPDX-License-Identifier: MIT
"""Mach3 / Mach4 post for RotatoCAM.

No comments are written: some Mach3 installs refuse files that contain them.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class MachPost(Post):
    controller_key = "open_mach"
    display_name = "Mach3 / Mach4, open shop"

    def post(self, toolpath, options):
        return render(toolpath, options, options.rotary_letter, "Mach3/Mach4",
                      end_code="M30", wrap_percent=False, comment_style="none")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, options.rotary_letter, "Mach3/Mach4",
                              end_code="M30", wrap_percent=False, comment_style="none")
