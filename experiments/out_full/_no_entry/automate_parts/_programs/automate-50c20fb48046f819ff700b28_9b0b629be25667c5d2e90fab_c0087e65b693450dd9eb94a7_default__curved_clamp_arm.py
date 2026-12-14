import math

import sand3d as s3d


def curved_clamp_arm_alone():
    b0 = curved_clamp_arm_body()
    return s3d.assembly("curved_clamp_arm_alone", b0)


def curved_clamp_arm_body():
    return s3d.group(
        "curved_clamp_arm_body",
        s3d.transform(curved_clamp_arm("curved_clamp_arm"), x=0, y=0, z=33.84, rx=0, ry=0, rz=0),
    )


def curved_clamp_arm(name, w=111.72, t=10, h=67.67, eye_d=8.7, edge_r=2):
    eye = (-42.96, 25.18)
    inner = (-2.96, eye[1])
    bowl = (14.2, 64.6)
    heel = (-12.57, 15.18)
    outer = (inner[0], 74.4)
    tip = (47.04, -2.82)
    cap = 8
    ri = 32
    rb = 75
    rh = 40
    ro = 100
    a = direction(heel, eye)
    b = direction(outer, heel)
    c = direction(outer, tip)
    d = direction(bowl, tip)
    e = direction(bowl, inner)
    outline = s3d.poly(
        [
            (eye[0] + cap, eye[1]),
            s3d.arc(center=eye, r=cap, start=0, end=a),
            s3d.arc(center=heel, r=rh, start=a, end=b + 360),
            s3d.arc(center=outer, r=ro, start=b, end=c),
            s3d.arc(center=tip, r=cap, start=c, end=90),
            (tip[0], tip[1]),
            s3d.arc(center=bowl, r=rb, start=d, end=e),
            s3d.arc(center=inner, r=ri, start=e, end=-180),
        ]
    )
    arm = s3d.extrude(name, outline, t, both=True)
    arm = s3d.hole(arm, eye_d, on=eye)
    arm = round_edges(arm, edge_r)
    return s3d.at(arm, rx=90)


def direction(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def round_edges(arm, r):
    return s3d.fillet(arm, r, edges="top bottom")
