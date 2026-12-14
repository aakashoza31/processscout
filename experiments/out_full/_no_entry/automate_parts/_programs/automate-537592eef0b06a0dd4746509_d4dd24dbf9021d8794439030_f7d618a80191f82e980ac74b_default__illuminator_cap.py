import math

import sand3d as s3d


def illuminator_cap_alone():
    b0 = illuminator_cap_body()
    return s3d.assembly("illuminator_cap_alone", b0)


def illuminator_cap_body():
    return s3d.group(
        "illuminator_cap_body",
        s3d.transform(illuminator_cap("illuminator_cap"), x=0, y=0, z=23.37, rx=0, ry=0, rz=0),
    )


def illuminator_cap(
    name,
    diameter=43.18,
    thickness=9.525,
    bore_d=24.89,
    neck_d=31.24,
    flange_t=3.175,
    bore_depth=3.81,
    rim_r=1.27,
    entry_d=26.16,
):
    flange = s3d.extrude(name, s3d.circle(diameter), flange_t)
    flange = round_rim(flange, rim_r)
    flange = s3d.at(flange, rx=-90, y=thickness / 2 - flange_t)
    neck_length = thickness - flange_t
    neck = s3d.extrude("neck", s3d.circle(neck_d), neck_length)
    neck = s3d.chamfer(neck, (neck_d - entry_d) / 2, edges="bottom", angle=45)
    neck = s3d.at(neck, rx=-90, y=-thickness / 2)
    cap = s3d.join(flange, neck)
    cap = blind_bore(cap, bore_d, bore_depth)
    return cap


def round_rim(ob, radius):
    return s3d.fillet(ob, radius, edges="top bottom")


def blind_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=s3d.bbox(ob, "-Y"), depth=depth)
