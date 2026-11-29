# SPDX-License-Identifier: MIT
"""Centroid (Acorn / Oak) post for RotatoCAM.

Set the rotary letter to match your control.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class CentroidPost(Post):
    controller_key = "open_centroid"
    display_name = "Centroid (Acorn / Oak), open shop"

    def post(self, toolpath, options):
        return render(toolpath, options, options.rotary_letter, "Centroid (Acorn/Oak)",
                      end_code="M30", wrap_percent=False, comment_style="paren")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, options.rotary_letter, "Centroid (Acorn/Oak)",
                              end_code="M30", wrap_percent=False, comment_style="paren")
