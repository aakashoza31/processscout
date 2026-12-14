import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=24.95, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=24.9,
    t=8,
    h=49.9,
    corner_r=4,
    large_d=15.6,
    middle_d=13.6,
    bore_d=3.3,
    pitch=30,
    offset_x=3.45,
    offset_z=0.95,
    skin=1,
):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner_r), t, both=True)
    plate = s3d.at(plate, rx=90)
    plate = recesses(plate, large_d, middle_d, pitch, offset_x, offset_z, t, skin)
    return cross_drill(plate, w, bore_d, pitch, offset_z)


def recesses(ob, large_d, middle_d, pitch, offset_x, offset_z, t, skin):
    face = s3d.Frame((0, -t / 2, 0), (0, -1, 0), up=(0, 0, 1))
    outer = s3d.grid(1, 2, py=pitch, on=face.move(x=-offset_x, y=offset_z))
    ob = s3d.hole(ob, large_d, depth=t - skin, on=outer)
    return s3d.hole(ob, middle_d, depth=t - skin, on=face.move(x=offset_x, y=offset_z))


def cross_drill(ob, w, d, pitch, offset_z):
    right = s3d.Frame((w / 2, 0, offset_z), (1, 0, 0), up=(0, 0, 1))
    ob = s3d.hole(ob, d, depth=w / 2, on=s3d.grid(1, 2, py=pitch, on=right))
    left = s3d.Frame((-w / 2, 0, offset_z), (-1, 0, 0))
    return s3d.hole(ob, d, depth=w / 2, on=left)
