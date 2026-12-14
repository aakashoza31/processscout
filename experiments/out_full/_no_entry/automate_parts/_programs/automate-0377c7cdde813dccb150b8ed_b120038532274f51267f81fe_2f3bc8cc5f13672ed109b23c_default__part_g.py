import math

import sand3d as s3d


def part_g_alone():
    b0 = part_g_body()
    return s3d.assembly("part_g_alone", b0)


def part_g_body():
    return s3d.group(
        "part_g_body",
        s3d.transform(part_g("part_g"), x=0, y=0, z=242.99, rx=0, ry=0, rz=0),
    )


def part_g(name, w=439.78, t=5, h=485.98):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    opening = s3d.at(
        s3d.extrude("opening", s3d.rect(w - 110, h - 80, r=10), t + 2, both=True), rx=90
    )
    frame = s3d.cut(plate, opening)
    s3d.hole(frame, 8, on=s3d.grid(2, 5, w - 33, (h - 100) / 4))
    s3d.hole(frame, 7, on=s3d.grid(2, 5, w - 55, (h - 100) / 4))
    return frame
