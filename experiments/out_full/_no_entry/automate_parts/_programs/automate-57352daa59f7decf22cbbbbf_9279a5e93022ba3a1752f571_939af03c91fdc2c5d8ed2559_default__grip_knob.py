import math

import sand3d as s3d


def grip_knob_alone():
    b0 = grip_knob_body()
    return s3d.assembly("grip_knob_alone", b0)


def grip_knob_body():
    return s3d.group(
        "grip_knob_body",
        s3d.transform(grip_knob("grip_knob"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def grip_knob(
    name, height=5, body_d=10, stem_d=4, center_spacing=5, socket_width=3.2, socket_depth=3
):
    radius = body_d / 2
    tip_radius = stem_d / 2
    body_y = (center_spacing + tip_radius - radius) / 2
    tip_y = body_y - center_spacing
    tangent_angle = math.degrees(math.asin((radius - tip_radius) / center_spacing))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, body_y), r=radius, start=-tangent_angle, end=180 + tangent_angle),
            s3d.arc(
                center=(0, tip_y), r=tip_radius, start=180 + tangent_angle, end=360 - tangent_angle
            ),
        ]
    )
    knob = s3d.extrude(name, outline, height, both=True)
    square_socket(knob, socket_width, socket_depth, body_y)
    return knob


def square_socket(ob, width, depth, y):
    return s3d.pocket(ob, s3d.rect(width, width), depth=depth, on=ob.face("bottom").move(y=-y))
