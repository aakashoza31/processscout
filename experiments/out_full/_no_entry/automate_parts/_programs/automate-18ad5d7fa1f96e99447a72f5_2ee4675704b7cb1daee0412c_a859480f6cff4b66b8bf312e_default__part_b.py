import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def part_b(name, w=45, length=200, h=30, notch=20, ramp_run=80, ramp_slope=0.2, bevel=10):
    end = length / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-end, -top),
            (end - bevel, -top),
            (end, -top + bevel),
            (end, top),
            (notch / 2, top),
            (notch / 2, 0),
            (-notch / 2, 0),
            (-notch / 2, top),
            (-end + ramp_run, top),
            (-end, top - ramp_run * ramp_slope),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    body = cross_bore(body, 5.02, 55.11, -4.97)
    body = cross_bore(body, 5.01, -49.99, -5.09)
    return body


def cross_bore(body, diameter, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))
