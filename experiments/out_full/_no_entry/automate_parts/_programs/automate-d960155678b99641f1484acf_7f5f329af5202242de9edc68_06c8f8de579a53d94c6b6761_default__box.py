import math

import sand3d as s3d


def box_alone():
    b0 = box_body()
    return s3d.assembly("box_alone", b0)


def box_body():
    return s3d.group(
        "box_body",
        s3d.transform(box("box"), x=0, y=0, z=51, rx=0, ry=0, rz=0),
    )


def box(name, w=169, depth=30, h=102, t=4):
    back = s3d.at(s3d.extrude(name, s3d.rect(w, t), h, both=True), y=(depth - t) / 2)
    ends = s3d.at(
        s3d.extrude("returns", s3d.rect(t, depth - t), h, both=True),
        on=s3d.grid(2, 1, w - t),
        y=-t / 2,
    )
    floor = s3d.at(s3d.extrude("floor", s3d.rect(w, depth - t), t), y=-t / 2, z=-h / 2)
    back = s3d.join(back, ends, floor)
    return retaining_groove(back, w, depth, h, t)


def retaining_groove(part, w, depth, h, t):
    tool = s3d.at(
        s3d.extrude("groove", s3d.rect(w - t, t / 2), h - t / 2),
        y=-depth / 2 + t - t / 4,
        z=-h / 2 + t / 2,
    )
    return s3d.cut(part, tool)
