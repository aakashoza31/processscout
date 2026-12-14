import math

import sand3d as s3d


def clamp_base_alone():
    b0 = clamp_base_body()
    return s3d.assembly("clamp_base_alone", b0)


def clamp_base_body():
    return s3d.group(
        "clamp_base_body",
        s3d.transform(clamp_base("clamp_base"), x=0, y=0, z=13.12, rx=0, ry=0, rz=0),
    )


def clamp_base(name, w=76.2, d=63.37, h=25.4):
    body = s3d.extrude(name, s3d.rect(50.8, 38.1, r=6), h, both=True)
    cap = s3d.at(s3d.extrude("cap", s3d.circle(53.34), h, both=True), y=3.92)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(50.8, 16, r=3), h, both=True), y=-20)
    ears = s3d.at(s3d.extrude("ears", s3d.rect(w, 6.35, r=2), h, both=True), y=-29.61)
    s3d.join(body, cap, neck, ears)
    s3d.hole(body, 29.46, on=(0, 3.92))
    s3d.hole(body, 15.24, on=(-14.73, 3.92))
    s3d.hole(body, 22.61, on=(0, -32.79))
    face = s3d.Frame((0, -29.61, 0), normal=(0, 1, 0))
    s3d.hole(body, 5.59, depth=6.35, on=s3d.grid(2, 2, 66.04, 15.24, on=face))
    return body
