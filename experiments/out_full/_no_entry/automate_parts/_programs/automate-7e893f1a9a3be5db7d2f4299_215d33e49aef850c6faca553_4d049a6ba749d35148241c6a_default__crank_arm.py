import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def crank_arm(name, w=40, length=72, thick=38, bore_d=15):
    arm = s3d.extrude(
        name,
        s3d.poly(
            [
                (-w / 4, -length / 2),
                (w / 4, -length / 2),
                (w / 2, -length / 4),
                (w / 2, -length / 10),
                (w / 4, length / 6),
                (w * 0.42, length / 6),
                (w * 0.08, length / 2),
                (0, length * 0.90 / 2),
                (-w * 0.08, length / 2),
                (-w * 0.42, length / 6),
                (-w / 4, length / 6),
                (-w / 2, -length / 10),
                (-w / 2, -length / 4),
            ]
        ),
        thick,
        both=True,
    )
    make_bore(arm, bore_d)
    return arm


def make_bore(ob, d):
    s3d.hole(ob, d, on=s3d.local(ob, y=-4))
