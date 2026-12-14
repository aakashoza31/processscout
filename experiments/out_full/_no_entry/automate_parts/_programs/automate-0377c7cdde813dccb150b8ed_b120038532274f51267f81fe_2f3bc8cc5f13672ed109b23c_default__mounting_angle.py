import math

import sand3d as s3d


def mounting_angle_alone():
    b0 = mounting_angle_body()
    return s3d.assembly("mounting_angle_alone", b0)


def mounting_angle_body():
    return s3d.group(
        "mounting_angle_body",
        s3d.transform(mounting_angle("mounting_angle"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def mounting_angle(name, length=410, width=20, height=60):
    t = 5
    base = s3d.at(s3d.extrude("base", s3d.rect(length, width), t, both=True), z=-height / 2 + t / 2)
    wall_h = height - t
    left = s3d.at(
        s3d.extrude("end", s3d.rect(t, width), wall_h, both=True), x=-length / 2 + t / 2, z=t / 2
    )
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.join(base, left, right)
    s3d.hole(base, 8.5, on=s3d.grid(4, 1, length * 0.25).move(z=-height / 2))
    s3d.hole(base, 8.5, on=[(0, 0, -height / 2)])
    pitch = (height - 15) / 3
    lf = s3d.grid(
        1,
        4,
        0,
        pitch,
        on=s3d.Frame((-length / 2 + t / 2, 0, -height / 2 + t), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    rf = s3d.grid(
        1,
        4,
        0,
        pitch,
        on=s3d.Frame((length / 2 - t / 2, 0, -height / 2 + t), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    s3d.hole(base, 4, on=lf)
    s3d.hole(base, 4, on=rf)
    return base
