import math

import sand3d as s3d


def pipe_flange_alone():
    b0 = pipe_flange_body()
    return s3d.assembly("pipe_flange_alone", b0)


def pipe_flange_body():
    return s3d.group(
        "pipe_flange_body",
        s3d.transform(pipe_flange("pipe_flange"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def pipe_flange(
    name,
    height=50,
    bore=31.55,
    upper_bore=36.8,
    shaft=41.8,
    flange=56,
    lower_d=36.55,
    wall=2.5,
    step_z=2.74,
    flange_z=14.58,
    flange_t=2.02,
    cup_z=-5.58,
    tip_d=11.86,
    inner_tip_d=8.75,
    cone_angle=26.3,
    shoulder_angle=59.62,
):
    inside = bore / 2
    outside = lower_d / 2
    centre_r = inside - wall
    bottom = -height / 2
    inner_bottom = bottom + wall
    a = math.radians(shoulder_angle)
    slope = math.tan(math.radians(cone_angle))
    shoulder_slope = math.tan(a)
    outer_r = centre_r + 2 * wall * math.cos(a)
    outer_z = cup_z - 2 * wall * math.sin(a)
    inner_r = centre_r + wall * math.cos(a)
    inner_z = cup_z - wall * math.sin(a)
    outer_join_z = (outer_r - tip_d / 2 + slope * bottom - shoulder_slope * outer_z) / (
        slope - shoulder_slope
    )
    inner_join_z = (inner_r - inner_tip_d / 2 + slope * inner_bottom - shoulder_slope * inner_z) / (
        slope - shoulder_slope
    )
    outer_join_r = tip_d / 2 + slope * (outer_join_z - bottom)
    inner_join_r = inner_tip_d / 2 + slope * (inner_join_z - inner_bottom)
    outline = s3d.poly(
        [
            (0, bottom),
            (tip_d / 2, bottom),
            (outer_join_r, outer_join_z),
            (outer_r, outer_z),
            s3d.arc(center=(centre_r, cup_z), r=2 * wall, start=-shoulder_angle, end=0),
            (outside, step_z - wall),
            (shaft / 2, step_z - wall),
            (shaft / 2, flange_z),
            (flange / 2, flange_z),
            (flange / 2, flange_z + flange_t),
            (shaft / 2, flange_z + flange_t),
            (shaft / 2, height / 2),
            (upper_bore / 2, height / 2),
            (upper_bore / 2, step_z),
            (inside, step_z),
            (inside, cup_z),
            s3d.arc(center=(centre_r, cup_z), r=wall, start=0, end=-shoulder_angle),
            (inner_join_r, inner_join_z),
            (inner_tip_d / 2, inner_bottom),
            (0, inner_bottom),
        ]
    )
    return s3d.revolve(name, outline)
