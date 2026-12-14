import math

import sand3d as s3d


def focus_adjustment_knob_alone():
    b0 = focus_adjustment_knob_body()
    return s3d.assembly("focus_adjustment_knob_alone", b0)


def focus_adjustment_knob_body():
    return s3d.group(
        "focus_adjustment_knob_body",
        s3d.transform(
            focus_adjustment_knob("focus_adjustment_knob"), x=0, y=0, z=8.26, rx=0, ry=0, rz=0
        ),
    )


def focus_adjustment_knob(
    name,
    diameter=20.97,
    height=16.52,
    bore_d=6.35,
    shaft_d=19.25,
    shaft_length=5.08,
    band=3.81,
    crown_radius=2.54,
    recess_d=13.46,
    recess_depth=1.28,
    teeth=60,
):
    radius = diameter / 2
    bottom = -height / 2
    crown_base = bottom + 2 * band + shaft_length
    top = height / 2
    shoulder = shaft_d / 2
    rounding_z = top - crown_radius
    outline = s3d.poly(
        [
            (0, bottom),
            (shoulder, bottom),
            (shoulder, crown_base),
            (radius, crown_base),
            (radius, rounding_z),
            s3d.arc(center=(radius - crown_radius, rounding_z), r=crown_radius, start=0, end=90),
            (0, top),
        ]
    )
    knob = s3d.revolve(name, outline)
    knob = grip_teeth(knob, radius, shoulder, bottom, band, teeth)
    knob = grip_teeth(knob, radius, shoulder, bottom + band + shaft_length, band, teeth)
    return s3d.hole(knob, bore_d, on=knob.face("top"), cbore=(recess_d, recess_depth))


def grip_teeth(knob, radius, root, bottom, length, count):
    angle = math.radians(180 / count)
    triangle = s3d.poly(
        [
            (root * math.cos(angle), -root * math.sin(angle)),
            (radius, 0),
            (root * math.cos(angle), root * math.sin(angle)),
        ]
    )
    tool = s3d.extrude("grip tooth", triangle, length)
    return s3d.join(knob, s3d.at(tool, on=s3d.ring(count, 0), z=bottom))
