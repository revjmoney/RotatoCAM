# SPDX-License-Identifier: MIT
"""Genmitsu (4040-PRO / 3030 PROVer MAX) post for RotatoCAM.

For machines with the rotary kit. The rotary answers to A only.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class GenmitsuPost(Post):
    controller_key = "open_genmitsu"
    display_name = "Genmitsu (4040-PRO / 3030 PROVer MAX), open shop"
    pinned_rotary_letter = "A"

    def post(self, toolpath, options):
        return render(toolpath, options, "A", "Genmitsu (Grbl 1.1f ARM32)",
                      end_code="M30", wrap_percent=False, comment_style="semicolon")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, "A", "Genmitsu (Grbl 1.1f ARM32)",
                              end_code="M30", wrap_percent=False, comment_style="semicolon")
