# SPDX-License-Identifier: MIT
"""MASSO post for RotatoCAM.

Tool length comes from the MASSO tool table. The rotary is commonly A.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class MassoPost(Post):
    controller_key = "open_masso"
    display_name = "MASSO, open shop"

    def post(self, toolpath, options):
        return render(toolpath, options, options.rotary_letter, "MASSO",
                      end_code="M30", wrap_percent=False, comment_style="paren")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, options.rotary_letter, "MASSO",
                              end_code="M30", wrap_percent=False, comment_style="paren")
