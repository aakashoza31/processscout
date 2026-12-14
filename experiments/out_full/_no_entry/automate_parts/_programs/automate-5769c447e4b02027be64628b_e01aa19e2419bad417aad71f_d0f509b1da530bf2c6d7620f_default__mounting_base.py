import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def mounting_base(
    name,
    diameter=88.9,
    thickness=12.7,
    bore_d=6.35,
    notch_pitch=57.15,
    right_width=20.62,
    left_width=23.8,
    top_width=17.45,
    bottom_width=14.27,
    offset_x=-0.29,
    offset_y=0.22,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, right_width, bore_d / 2, 0)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, top_width, bore_d / 2, 90)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, left_width, bore_d / 2, 180)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, bottom_width, bore_d / 2, 270)
    plate = s3d.hole(plate, bore_d)
    return s3d.at(plate, x=offset_x, y=offset_y)


def notch(plate, radius, thickness, pitch, width, fillet_r, angle):
    half = width / 2
    cy = half + fillet_r
    cx = math.sqrt((radius - fillet_r) ** 2 - cy**2)
    tangent = math.degrees(math.atan2(cy, cx))
    outline = s3d.poly(
        [
            (pitch, -half),
            s3d.arc(center=(pitch, 0), r=half, start=270, end=90),
            (cx, half),
            s3d.arc(center=(cx, cy), r=fillet_r, start=270, end=360 + tangent),
            (radius * 2, radius),
            (radius * 2, -radius),
            s3d.arc(center=(cx, -cy), r=fillet_r, start=-tangent, end=90),
            (pitch, -half),
        ]
    )
    tool = s3d.extrude("open_notch", outline, thickness * 2, both=True)
    tool = s3d.at(tool, rz=angle)
    return s3d.cut(plate, tool)
