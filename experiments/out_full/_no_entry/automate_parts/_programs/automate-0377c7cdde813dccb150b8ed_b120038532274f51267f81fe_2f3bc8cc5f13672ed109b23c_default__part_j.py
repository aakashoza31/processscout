import math

import sand3d as s3d


def part_j_alone():
    b0 = part_j_body()
    return s3d.assembly("part_j_alone", b0)


def part_j_body():
    return s3d.group(
        "part_j_body",
        s3d.transform(part_j("part_j"), x=0, y=0, z=256.5, rx=0, ry=0, rz=0),
    )


def part_j(name, w=430, t=5, h=513):
    opening_w = w - 90
    opening_h = h - 82
    frame = s3d.extrude(name, s3d.rect(w, h, r=2), t, both=True)
    aperture = s3d.extrude("aperture", s3d.rect(opening_w, opening_h, r=8), t + 2, both=True)
    s3d.cut(frame, aperture)
    side_holes = s3d.grid(2, 10, opening_w + 10, (opening_h - 70) / 9)
    s3d.hole(frame, 5, on=side_holes)
    frame = s3d.transform(frame, rx=90, y=h / 2)
    return s3d.at(frame, z=h / 2)
