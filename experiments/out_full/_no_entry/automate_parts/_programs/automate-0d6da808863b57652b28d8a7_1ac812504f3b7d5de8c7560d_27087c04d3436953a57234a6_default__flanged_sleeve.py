import math

import sand3d as s3d


def flanged_sleeve_alone():
    b0 = flanged_sleeve_body()
    return s3d.assembly("flanged_sleeve_alone", b0)


def flanged_sleeve_body():
    return s3d.group(
        "flanged_sleeve_body",
        s3d.transform(flanged_sleeve("flanged_sleeve"), x=0, y=0, z=28.5, rx=0, ry=0, rz=0),
    )


def flanged_sleeve(
    name, flange_d=42, flange_t=6, body_d=21, body_l=51, bore_d=12, hole_d=4.5, hole_pitch=22.62
):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_t), z=-28.5)
    tube = s3d.at(s3d.cylinder("sleeve", body_d, body_l), z=-22.5)
    part = s3d.join(flange, tube)
    s3d.hole(part, bore_d, depth=57, on=(0, 0))
    holes = s3d.grid(2, 2, hole_pitch, hole_pitch)
    s3d.hole(part, hole_d, depth=6, on=holes.move(z=-28.5))
    return part
