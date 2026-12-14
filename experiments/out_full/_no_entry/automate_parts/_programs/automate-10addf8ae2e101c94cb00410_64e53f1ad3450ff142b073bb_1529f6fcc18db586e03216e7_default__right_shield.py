import math

import sand3d as s3d


def right_shield_alone():
    b0 = right_shield_body()
    return s3d.assembly("right_shield_alone", b0)


def right_shield_body():
    return s3d.group(
        "right_shield_body",
        s3d.transform(right_shield("right_shield"), x=0, y=0, z=10.05, rx=0, ry=0, rz=0),
    )


def right_shield(name, w=8.25, d=9, h=20, t=1, lip=1.8, step_h=5, notch_h=6, radius=0.6):
    x0 = -w / 2
    z0 = -h / 2
    back = s3d.at(s3d.extrude(name, s3d.rect(t, d), h, both=True), x=x0 + t / 2)
    side = s3d.at(s3d.extrude("side", s3d.rect(w, t), h, both=True), y=(d - t) / 2)
    floor = s3d.at(s3d.extrude("floor", s3d.rect(w, d), t, both=True), z=z0 + t / 2)
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(w, lip), h / 2 - t, both=True),
        y=(-d + lip) / 2,
        z=(h / 2 + t) / 2,
    )
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(w, t / 2), step_h, both=True),
        y=-d / 2 + t / 4,
        z=t - step_h / 2,
    )
    return s3d.join(back, side, floor, upper, lower)
