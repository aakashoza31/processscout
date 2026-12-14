import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def part_b(name, w=620, d=330, t=15):
    rail = 1
    side = s3d.extrude("side_rail", s3d.rect(rail, d), t, both=True)
    side = s3d.at(side, x=-w / 2 + rail / 2)
    other = s3d.transform(s3d.copy(side), mirror="x")
    end = s3d.extrude("end_rail", s3d.rect(w, rail), t, both=True)
    end = s3d.at(end, y=d / 2 - rail / 2)
    return s3d.join(side, other, end)
