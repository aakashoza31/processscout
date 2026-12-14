import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def part_d(
    name,
    diameter=80.62,
    height=60,
    bore_d=70.71,
    pin_d=15,
    pin_pitch=74.86,
    cavity_depth=43.71,
    pin_z=4.76,
    groove_d=78.64,
    groove_width=2,
    groove_pitch=2.5,
    groove_start=21,
    relief_height=5.93,
    relief_y=22.5,
):
    body = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(body, bore_d, depth=cavity_depth, on=body.face("-Z"))
    pin_bores(body, pin_d, pin_pitch, pin_z, diameter)
    ring_grooves(body, diameter, groove_d, groove_width, groove_pitch, groove_start)
    skirt_reliefs(body, diameter, height, relief_height, relief_y)
    return body


def pin_bores(body, diameter, pitch, z, outside):
    frame = s3d.Frame((0, -outside / 2, z), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=frame)


def ring_grooves(body, outside, root, width, pitch, start):
    profile = s3d.poly(
        [(root / 2, -width / 2), (outside, -width / 2), (outside, width / 2), (root / 2, width / 2)]
    )
    tool = s3d.revolve("ring groove", profile)
    frames = s3d.grid(
        3, px=pitch, on=s3d.Frame((0, 0, start + width / 2 + pitch), normal=(1, 0, 0), up=(0, 1, 0))
    )
    s3d.cut(body, s3d.at(tool, on=frames, ry=90))


def skirt_reliefs(body, diameter, height, rise, y):
    profile = s3d.poly(
        [
            (y, -height / 2 - rise),
            (diameter, -height / 2 - rise),
            (diameter, -height / 2 + rise),
            (y + rise, -height / 2 + rise),
            s3d.arc(center=(y + rise, -height / 2), r=rise, start=90, end=180),
        ]
    )
    tool = s3d.extrude("skirt relief", profile, diameter * 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    twin = s3d.transform(s3d.copy(tool), mirror="y")
    s3d.cut(body, tool, twin)
