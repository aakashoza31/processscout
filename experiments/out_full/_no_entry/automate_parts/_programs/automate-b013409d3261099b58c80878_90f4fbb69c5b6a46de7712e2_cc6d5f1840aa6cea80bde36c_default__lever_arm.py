import math

import sand3d as s3d


def lever_arm_alone():
    b0 = lever_arm_body()
    return s3d.assembly("lever_arm_alone", b0)


def lever_arm_body():
    return s3d.group(
        "lever_arm_body",
        s3d.transform(lever_arm("lever_arm"), x=0, y=0, z=32.33, rx=0, ry=0, rz=0),
    )


def lever_arm(name, length=310.96, width=38.1, height=64.65, web=12.7, hole_d=4.76, edge_r=2.54):
    left = -146.44
    right = 153.55
    top = height / 2
    bottom = -28.69
    upper = [
        (left, top),
        (-100, 32),
        (-60, 28),
        (-20, 15),
        (30, -1),
        (75, -4),
        (118, -6),
        (140, -11),
        (right, -20),
    ]
    lower = [
        (right, -20),
        (153, -26),
        (145, bottom),
        (118, bottom),
        (118, -22.34),
        (31, -22.34),
        (31, bottom),
        (-10, bottom),
        (-65, -26),
        (-95, -24),
        (-115, -10),
        (left, -2),
    ]
    outline = s3d.poly(
        [s3d.spline(upper), s3d.spline(lower[:3]), *lower[3:9], s3d.spline(lower[8:]), (left, top)]
    )
    part = side_prism(name, outline, web, edge_r)
    heel = s3d.poly(
        [
            s3d.spline(upper[:4]),
            (31, bottom),
            (-10, bottom),
            (-65, -26),
            s3d.spline(lower[9:]),
            (left, top),
        ]
    )
    s3d.join(part, side_prism("heel", heel, width, edge_r))
    tip = s3d.poly(
        [
            (94, -5),
            s3d.spline([(94, -5), *upper[6:]]),
            s3d.spline(lower[:3]),
            *lower[3:6],
            (94, -22.34),
        ]
    )
    s3d.join(part, side_prism("tip", tip, width, edge_r))
    cross_bore(part, hole_d, -69.84, -16.97, width)
    cross_bore(part, hole_d, 130.49, -21.03, width)
    s3d.hole(part, 9.53, depth=web, on=s3d.Frame((left, 0, 11.56), normal=(-1, 0, 0)))
    return part


def side_prism(name, profile, width, r):
    ob = s3d.extrude(name, profile, width, both=True)
    s3d.fillet(ob, r, edges="top bottom")
    return s3d.at(ob, rx=90)


def cross_bore(part, diameter, x, z, width):
    return s3d.hole(part, diameter, on=s3d.Frame((x, -width / 2, z), normal=(0, -1, 0)))
