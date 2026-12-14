import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=38.23, rx=0, ry=0, rz=0),
    )


def part_d(name, w=101.6, d=101.6, h=76.45, bevel=5.08, floor=2.54):
    body = s3d.extrude(name, s3d.rect(w, d, r=w / 4), h, both=True)
    s3d.chamfer(body, bevel, angle=45, edges="top")
    cavity(body, w, d, h, floor)
    drain(body, floor * 6)
    pilot(body, w / 10, w / 2 - w / 10 - floor * 2.8, h - floor / 10)
    return body


def cavity(body, w, d, h, floor):
    opening = s3d.rect(w * 5 / 8, d * 3 / 4, r=w / 8)
    frame = s3d.Frame((-w * 7 / 80, 0, h / 2))
    s3d.pocket(body, opening, depth=h - floor, on=frame)


def drain(body, diameter):
    s3d.hole(body, diameter)


def pilot(body, diameter, x, depth):
    s3d.hole(body, diameter, on=body.face("top").move(x=x), depth=depth)
