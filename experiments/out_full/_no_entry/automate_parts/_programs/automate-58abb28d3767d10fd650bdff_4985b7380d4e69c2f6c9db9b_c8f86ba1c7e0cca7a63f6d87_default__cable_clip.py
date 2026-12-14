import math

import sand3d as s3d


def cable_clip_alone():
    b0 = cable_clip_body()
    return s3d.assembly("cable_clip_alone", b0)


def cable_clip_body():
    return s3d.group(
        "cable_clip_body",
        s3d.transform(cable_clip("cable_clip"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def cable_clip(name, w=63, d=25, h=40):
    t = d / 5
    bendx = w / 2 - t
    ylow = -d / 2
    yinside = ylow + t
    profile = s3d.poly(
        [
            (-w / 2, ylow),
            (bendx, ylow),
            (w / 2, -t / 2),
            (w / 2, d / 2),
            (bendx, d / 2),
            (bendx, -t / 2 + t),
            (bendx, yinside),
            (-w / 2, yinside),
        ]
    )
    clip = s3d.extrude(name, profile, h, both=True)
    s3d.hole(
        clip,
        5.5,
        on=[
            s3d.Frame((-21.5, ylow, -h / 4), normal=(0, -1, 0)),
            s3d.Frame((-21.5, ylow, h / 4), normal=(0, -1, 0)),
        ],
    )
    return clip
