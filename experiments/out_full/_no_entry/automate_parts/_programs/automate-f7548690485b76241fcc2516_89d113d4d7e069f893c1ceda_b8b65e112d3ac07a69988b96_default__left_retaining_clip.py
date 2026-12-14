import math

import sand3d as s3d


def left_retaining_clip_alone():
    b0 = left_retaining_clip_body()
    return s3d.assembly("left_retaining_clip_alone", b0)


def left_retaining_clip_body():
    return s3d.group(
        "left_retaining_clip_body",
        s3d.transform(
            left_retaining_clip("left_retaining_clip"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def left_retaining_clip(name, width=35, length=47.31, thickness=5):
    radius = width / 2
    inner_radius = radius - 2.5
    center_y = 6.34
    leg_bottom = -23.66
    outer_radius = length / 2 - center_y
    clip = s3d.at(s3d.extrude(name, s3d.circle(width), thickness, both=True), y=center_y)
    bore = s3d.at(
        s3d.extrude("bore", s3d.circle(inner_radius * 2), thickness + 2, both=True), y=center_y
    )
    s3d.cut(clip, bore)
    lower = s3d.at(
        s3d.box("lower_opening", width + 2, radius + 1, thickness + 2),
        y=center_y - (radius + 1) / 2,
        z=-(thickness + 2) / 2,
    )
    s3d.cut(clip, lower)
    leg_width = radius - inner_radius
    overlap = 5
    leg_length = center_y - leg_bottom + overlap
    legs = s3d.at(
        s3d.box("legs", leg_width, leg_length, thickness),
        x=radius - leg_width / 2,
        y=(center_y + leg_bottom + overlap) / 2,
        z=-thickness / 2,
    )
    other_leg = s3d.transform(s3d.copy(legs), mirror="x")
    s3d.join(clip, legs, other_leg)
    notch = s3d.at(
        s3d.box("crown_notch", 5.1, 1.5, thickness + 2),
        y=center_y + outer_radius - 0.5,
        z=-(thickness + 2) / 2,
    )
    s3d.cut(clip, notch)
    return clip
