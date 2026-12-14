import math

import sand3d as s3d


def right_retaining_clip_alone():
    b0 = right_retaining_clip_body()
    return s3d.assembly("right_retaining_clip_alone", b0)


def right_retaining_clip_body():
    return s3d.group(
        "right_retaining_clip_body",
        s3d.transform(
            right_retaining_clip("right_retaining_clip"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def right_retaining_clip(name, width=35, length=47.5, thickness=5):
    outer_radius = width / 2
    band = outer_radius - 15
    center_y = length / 2 - outer_radius
    inner_radius = outer_radius - band
    arc_path = s3d.arc(center=(0, center_y), r=(outer_radius + inner_radius) / 2, start=0, end=180)
    curved = s3d.extrude("curved_band", s3d.stroke(arc_path, band), thickness, both=True)
    leg_length = length - outer_radius
    leg_y = center_y - leg_length / 2
    leg_x = inner_radius + band / 2
    legs = s3d.at(s3d.extrude("legs", s3d.rect(band, leg_length), thickness, both=True), y=leg_y)
    legs = s3d.at(legs, x=leg_x)
    other = s3d.transform(s3d.copy(legs), mirror="x")
    s3d.join(curved, legs, other)
    return curved
