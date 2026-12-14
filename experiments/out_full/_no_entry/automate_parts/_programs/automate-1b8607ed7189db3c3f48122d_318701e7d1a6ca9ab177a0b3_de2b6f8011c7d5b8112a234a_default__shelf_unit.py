import math

import sand3d as s3d


def shelf_unit_alone():
    b0 = shelf_unit_body()
    return s3d.assembly("shelf_unit_alone", b0)


def shelf_unit_body():
    return s3d.group(
        "shelf_unit_body",
        s3d.transform(shelf_unit("shelf_unit"), x=0, y=0, z=985, rx=0, ry=0, rz=0),
    )


def shelf_unit(
    name, width=1427, depth=410, height=1970, letter_size=290, line_pitch=380, text_left=-536
):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    first = height / 2 - 250
    panel = s3d.cut(
        panel,
        lettering("H=197", letter_size, text_left, first, depth),
        lettering("B=142,7", letter_size, text_left, first - line_pitch, depth),
        lettering("(135)", letter_size, text_left - 18, first - 2 * line_pitch, depth),
        lettering("T=41", letter_size, text_left - 23, first - 3 * line_pitch, depth),
    )
    return clear_counters(panel, text_left + 60, first - line_pitch, depth, letter_size)


def lettering(words, size, left, z, depth):
    tool = s3d.extrude("lettering", s3d.text(words, size), depth, both=True)
    return s3d.at(tool, rx=90, x=left, z=z, anchor="-X")


def clear_counters(panel, x, z, depth, size):
    tool = s3d.extrude("counter", s3d.rect(size * 7 / 29, size * 15 / 29), depth, both=True)
    return s3d.cut(panel, s3d.at(tool, rx=90, x=x, z=z))
