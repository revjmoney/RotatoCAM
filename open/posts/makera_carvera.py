# SPDX-License-Identifier: MIT
"""Makera Carvera (C1 / Air / Z1) post for RotatoCAM.

Contributed by Johannes S. Frank (ExaltedRaddix), erizon.tech, and shared with permission. Written
to match the Carvera community profiles. The rotary answers to A only. Needs firmware 0.9.6 or
newer: on older firmware the A axis runs backwards.

EXPERIMENTAL. Verify every program on your machine and air-cut first. AS-IS, no warranty.
"""

from rotatocam.post._emit import render, render_program
from rotatocam.post.base import Post


class MakeraCarveraPost(Post):
    controller_key = "open_makera_carvera"
    display_name = "Makera Carvera (C1 / Air / Z1), open shop"
    pinned_rotary_letter = "A"
    file_extension = ".cnc"

    def post(self, toolpath, options):
        return render(toolpath, options, "A", "Makera Carvera (Smoothieware family, native A)",
                      end_code="G28\nM30", wrap_percent=False, comment_style="paren")

    def post_program(self, toolpath, spans, options):
        return render_program(toolpath, spans, options, "A", "Makera Carvera (Smoothieware family, native A)",
                              end_code="G28\nM30", wrap_percent=False, comment_style="paren")
