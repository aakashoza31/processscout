import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def part_c(name, w=381, d=279.4, t=25.4):
    frame = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    frame = aperture(frame, w - 4 * t, d - 4 * t)
    return rebate(frame, w - 2 * t, d - 3 * t, t / 2, t / 2)


def aperture(ob, w, d):
    return s3d.pocket(ob, s3d.rect(w, d), on=ob.face("top"))


def rebate(ob, w, d, shift, depth):
    return s3d.pocket(ob, s3d.rect(w, d), depth=depth, on=ob.face("top").move(y=shift))
