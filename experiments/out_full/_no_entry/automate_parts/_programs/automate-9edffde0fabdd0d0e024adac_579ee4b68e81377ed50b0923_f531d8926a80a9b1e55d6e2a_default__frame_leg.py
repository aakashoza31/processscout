import math

import sand3d as s3d


def frame_leg_alone():
    b0 = frame_leg_body()
    return s3d.assembly("frame_leg_alone", b0)


def frame_leg_body():
    return s3d.group(
        "frame_leg_body",
        s3d.transform(frame_leg("frame_leg"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def frame_leg(name, width=19.05, depth=76.2, height=127, radius=5.08):
    leg = s3d.extrude(name, s3d.rect(width, depth, r=radius), height, both=True)
    leg = s3d.chamfer(leg, radius, edges="top")
    return rebate(leg, width, depth, width, height / 4 - width / 6)


def rebate(leg, width, depth, height, elevation):
    tool = s3d.at(
        s3d.box("rebate", width, depth + width, height), x=-width / 2, z=elevation - height / 2
    )
    return s3d.cut(leg, tool)
