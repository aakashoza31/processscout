import math

import sand3d as s3d


def part_4_wet_roller_alone():
    b0 = part_4_wet_roller_body()
    return s3d.assembly("part_4_wet_roller_alone", b0)


def part_4_wet_roller_body():
    return s3d.group(
        "part_4_wet_roller_body",
        s3d.transform(part_4_wet_roller("part_4_wet_roller"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def part_4_wet_roller(
    name, diameter=101.6, width=61.91, bore_d=19.05, shaft_d=31.75, shaft_len=12.7, hub_len=49.21
):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), hub_len, both=True), y=6.35, rx=90)
    shaft = s3d.at(
        s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_len, both=True),
        y=-(width - shaft_len) / 2,
        rx=90,
    )
    s3d.join(body, shaft)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return body
