import math

import sand3d as s3d


def cylinder_head_alone():
    b0 = cylinder_head_body()
    return s3d.assembly("cylinder_head_alone", b0)


def cylinder_head_body():
    return s3d.group(
        "cylinder_head_body",
        s3d.transform(cylinder_head("cylinder_head"), x=0, y=0, z=261.4, rx=0, ry=0, rz=0),
    )


def cylinder_head(
    name,
    length=124.84,
    flange_d=483,
    bore_d=304.8,
    flange_back=-51.58,
    flange_front=-19.78,
    rear=-57.93,
    nose_d=323.9,
    cone_base_d=365,
    bolt_d=25.4,
    bolt_radius=215.9,
):
    front = length / 2
    # Radial section: rear seal groove, flange, tapered neck and nose chamfer.
    section = [
        (bore_d / 2, rear),
        (186.13, rear),
        (188.62, -52.07),
        (192.38, -52.07),
        (194.87, rear),
        (194.87, flange_back),
        (flange_d / 2, flange_back),
        (flange_d / 2, flange_front),
        (cone_base_d / 2, flange_front),
        (nose_d / 2, 49.92),
        (nose_d / 2, 56.32),
        (154, front),
        (bore_d / 2, front),
    ]
    part = s3d.revolve(name, section)
    part = s3d.transform(part, ry=90)
    bolt_holes(part, bolt_d, bolt_radius, flange_back, flange_front)
    return part


def bolt_holes(part, diameter, radius, back, front):
    return s3d.hole(
        part, diameter, on=s3d.ring(12, radius, on=s3d.Frame((front, 0, 0), normal=(1, 0, 0)))
    )
