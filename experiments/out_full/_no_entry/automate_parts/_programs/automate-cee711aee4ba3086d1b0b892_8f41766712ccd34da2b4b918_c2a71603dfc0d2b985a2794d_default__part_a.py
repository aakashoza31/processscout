import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=84.14, rx=0, ry=0, rz=0),
    )


def part_a(name, w=1473.2, d=787.4, h=168.28, bore_d=31.75):
    wall = 50.8
    frame = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * wall, d - 2 * wall), h + 2, both=True)
    s3d.cut(frame, opening)
    row_x = [644.52, 460.38, 276.22, -92.08, -460.38, -644.52]
    # Perforations enter through the two long walls, along Y.
    holes = s3d.at(s3d.cylinder("bore_tool", bore_d, wall), rx=90)
    for y in (-d / 2 + wall / 2, d / 2 - wall / 2):
        for x in row_x:
            tool = s3d.at(s3d.copy(holes), x=x, y=y, z=0)
            s3d.cut(frame, tool)
    return frame
