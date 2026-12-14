import math

import sand3d as s3d


def roller_support_bracket_alone():
    b0 = roller_support_bracket_body()
    return s3d.assembly("roller_support_bracket_alone", b0)


def roller_support_bracket_body():
    return s3d.group(
        "roller_support_bracket_body",
        s3d.transform(
            roller_support_bracket("roller_support_bracket"), x=0, y=0, z=80.97, rx=0, ry=0, rz=0
        ),
    )


def roller_support_bracket(
    name,
    w=130.18,
    t=6.35,
    h=161.93,
    crown_d=38.1,
    window_d=12.7,
    right_x=46.04,
    left_hole_x=-49.21,
    upper_hole_z=14.29,
    lower_hole_z=-65.09,
    left_hole_z=-61.91,
    window_left=-19.27,
    window_right=20.64,
    window_bottom=-39.69,
    window_top=10,
):
    radius = crown_d / 2
    crown_z = h / 2 - radius
    slope_angle = math.degrees(math.atan2(window_top - window_bottom, window_right - window_left))
    normal_angle = 180 - slope_angle
    outline = s3d.poly(
        [
            (w / 2, -h / 2),
            (w / 2, crown_z),
            s3d.arc(center=(right_x, crown_z), r=radius, start=0, end=normal_angle),
            (-w / 2, window_bottom - window_d / 2),
            (-w / 2, -h / 2),
            (-window_d, -h / 2),
            (-window_d, -h / 2 + t),
            (window_d, -h / 2 + t),
            (window_d, -h / 2),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = window_cut(
        plate, window_left, window_right, window_bottom, window_top, window_d, normal_angle
    )
    plate = mounting_bores(
        plate, t, right_x, crown_z, upper_hole_z, lower_hole_z, left_hole_x, left_hole_z
    )
    return s3d.at(plate, rx=90)


def window_cut(plate, left, right, bottom, top, diameter, angle):
    r = diameter / 2
    profile = s3d.poly(
        [
            (right + r, bottom),
            (right + r, top),
            s3d.arc(center=(right, top), r=r, start=0, end=angle),
            s3d.arc(center=(left, bottom), r=r, start=angle, end=270),
            (right, bottom - r),
            s3d.arc(center=(right, bottom), r=r, start=270, end=360),
        ]
    )
    return s3d.pocket(plate, profile, on=plate.face("top"))


def mounting_bores(plate, diameter, x, top, middle, bottom, left, left_z):
    face = plate.face("top")
    s3d.hole(plate, diameter, on=face.move(x=x, y=top))
    s3d.hole(plate, diameter, on=face.move(x=x, y=middle))
    s3d.hole(plate, diameter, on=face.move(x=x, y=bottom))
    return s3d.hole(plate, diameter, on=face.move(x=left, y=left_z))
