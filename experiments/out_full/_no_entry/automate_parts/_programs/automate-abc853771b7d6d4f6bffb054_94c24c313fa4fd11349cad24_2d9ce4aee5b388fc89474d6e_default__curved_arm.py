import math

import sand3d as s3d


def curved_arm_alone():
    b0 = curved_arm_body()
    return s3d.assembly("curved_arm_alone", b0)


def curved_arm_body():
    return s3d.group(
        "curved_arm_body",
        s3d.transform(curved_arm("curved_arm"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def curved_arm(
    name,
    w=722.5,
    d=395.09,
    t=19.05,
    small_d=88.9,
    large_d=177.8,
    inner_d=1524,
    outer_d=2032,
    bore_d=12.7,
):
    small = (-w / 2 + small_d / 2, -d / 2 + small_d / 2)
    large = (w / 2 - large_d / 2, d / 2 - large_d / 2)
    inner = (-383.65, 650.58)
    outer = (-324.07, 818.43)
    a = direction(outer, small)
    b = direction(outer, large)
    c = direction(inner, large)
    e = direction(inner, small)
    outline = s3d.poly(
        [
            s3d.arc(center=outer, r=outer_d / 2, start=a, end=b),
            s3d.arc(center=large, r=large_d / 2, start=b, end=c + 180),
            s3d.arc(center=inner, r=inner_d / 2, start=c, end=e),
            s3d.arc(center=small, r=small_d / 2, start=e + 180, end=a + 360),
        ]
    )
    arm = s3d.extrude(name, outline, t, both=True)
    return drill_pivot(arm, bore_d, small)


def direction(center, point):
    return math.degrees(math.atan2(point[1] - center[1], point[0] - center[0]))


def drill_pivot(arm, diameter, center):
    return s3d.hole(arm, diameter, on=center)
