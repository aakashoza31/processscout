import math

import sand3d as s3d


def pinion_alone():
    b0 = pinion_body()
    return s3d.assembly("pinion_alone", b0)


def pinion_body():
    return s3d.group(
        "pinion_body",
        s3d.transform(pinion("pinion"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def pinion(
    name,
    diameter=14,
    thickness=4,
    bore_d=3,
    tip_d=17,
    tooth_count=5,
    pitch=30,
    tip_half_angle=4,
    root_half_angle=8,
    centre_y=-0.75,
):
    core = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    core = s3d.hole(core, bore_d)
    core = add_teeth(
        core,
        diameter / 2,
        tip_d / 2,
        thickness,
        tooth_count,
        pitch,
        tip_half_angle,
        root_half_angle,
    )
    return s3d.at(core, y=centre_y)


def add_teeth(core, root_r, tip_r, thickness, count, pitch, tip_angle, root_angle):
    a = math.radians(root_angle)
    b = math.radians(tip_angle)
    outline = s3d.poly(
        [
            (root_r * math.cos(a), -root_r * math.sin(a)),
            (tip_r * math.cos(b), -tip_r * math.sin(b)),
            s3d.arc(center=(0, 0), r=tip_r, start=-tip_angle, end=tip_angle),
            (root_r * math.cos(a), root_r * math.sin(a)),
        ]
    )
    tooth = s3d.extrude("tooth", outline, thickness, both=True)
    teeth = s3d.at(
        tooth, on=s3d.ring(count, 0, start=90 - (count - 1) * pitch / 2, angle=(count - 1) * pitch)
    )
    return s3d.join(core, teeth)
