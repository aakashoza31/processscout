import math

import sand3d as s3d


def crank_alone():
    b0 = crank_body()
    return s3d.assembly("crank_alone", b0)


def crank_body():
    return s3d.group(
        "crank_body",
        s3d.transform(crank("crank"), x=0, y=0, z=7000, rx=0, ry=0, rz=0),
    )


def crank(
    name,
    length=19000,
    thick=1000,
    height=14000,
    bore_d=4000,
    pin_d=2000,
    head_x=-2500,
    pin_x=-6500,
    shoulder_x=8000,
    sector_angle=220,
):
    r = height / 2
    inner = bore_d / 2
    a = (360 - sector_angle) / 2
    c = math.cos(math.radians(a))
    sn = math.sin(math.radians(a))
    outline = s3d.poly(
        [
            (head_x + inner * c, inner * sn),
            (head_x + r * c, r * sn),
            s3d.arc(center=(head_x, 0), r=r, start=a, end=360 - a),
            (head_x + inner * c, -inner * sn),
            s3d.arc(center=(head_x, 0), r=inner, start=360 - a, end=a),
        ]
    )
    head = s3d.extrude(name, outline, thick, both=True)
    arm = arrow_arm("arm", head_x - inner, shoulder_x, length / 2, thick)
    head = s3d.join(head, arm)
    head = pin_bore(head, pin_d, pin_x)
    return s3d.at(head, rx=90)


def arrow_arm(name, start, shoulder, tip, half_width):
    p = s3d.poly(
        [
            (start, -half_width),
            (shoulder, -half_width),
            (shoulder, -2 * half_width),
            (tip, 0),
            (shoulder, 2 * half_width),
            (shoulder, half_width),
            (start, half_width),
        ]
    )
    return s3d.extrude(name, p, half_width, both=True)


def pin_bore(ob, d, x):
    return s3d.hole(ob, d, on=(x, 0))
