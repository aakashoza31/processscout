import math
import sand3d as s3d


def curved_arm_slider():
    fixed_base = fixed_base_body()
    moving_arm = arm(fixed_base, "moving_arm", x=-275.49, y=111.78, z=71.09)
    return s3d.assembly("curved_arm_slider", fixed_base, moving_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_arm = s3d.at(moving_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_arm, frame, kind="prismatic", range=(-71.1, 0))
    return moving_arm


def fixed_base_body():
    round_disc_piece = s3d.transform(round_disc("round_disc_piece"), x=-275.49, y=111.78, z=28.55, rx=0, ry=0, rz=0)
    return s3d.group("fixed_base", round_disc_piece)


def moving_arm_body(name):
    piece = s3d.transform(curved_arm(f"{name}_piece"), x=316.8, y=-153.09, z=9.52, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def curved_arm(name, w=722.5, d=395.09, t=19.05, small_d=88.9, large_d=177.8, inner_d=1524, outer_d=2032, bore_d=12.7):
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


def round_disc(name):
    ob = s3d.extrude(name, s3d.circle(254.0), 57.15, both=True)
    s3d.hole(ob, 15.88)
    return s3d.at(ob)
