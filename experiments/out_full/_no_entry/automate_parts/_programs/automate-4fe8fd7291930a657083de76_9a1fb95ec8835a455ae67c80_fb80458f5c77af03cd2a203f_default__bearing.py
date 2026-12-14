import math

import sand3d as s3d


def bearing_alone():
    b0 = bearing_body()
    return s3d.assembly("bearing_alone", b0)


def bearing_body():
    return s3d.group(
        "bearing_body",
        s3d.transform(bearing("bearing"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def bearing(
    name,
    d=22,
    width=7,
    bore_d=8,
    chamfer=0.33,
    race_d=15,
    race_r=1.69,
    slot_width=1.32,
    recess=1,
    lip_d=10,
    rim_d=20,
    shield_lip=0.29,
    shield_depth=0.27,
):
    r = d / 2
    ri = bore_d / 2
    h = width / 2
    profile = [
        (ri + chamfer, -h),
        (r - chamfer, -h),
        (r, -h + chamfer),
        (r, h - chamfer),
        (r - chamfer, h),
        (ri + chamfer, h),
        (ri, h - chamfer),
        (ri, -h + chamfer),
    ]
    body = s3d.revolve(name, profile)
    body = raceway(body, race_d / 2, race_r, slot_width, width - 2 * recess)
    body = face_recess(body, lip_d / 2, rim_d / 2, h, recess, shield_lip, shield_depth)
    return s3d.at(body, rx=90)


def raceway(ob, radius, radius_cut, slot_width, length):
    groove = s3d.revolve(
        "raceway", s3d.poly([s3d.arc(center=(radius, 0), r=radius_cut, start=0, end=360)])
    )
    slot = s3d.revolve(
        "race clearance",
        [
            (radius - slot_width / 2, -length / 2),
            (radius + slot_width / 2, -length / 2),
            (radius + slot_width / 2, length / 2),
            (radius - slot_width / 2, length / 2),
        ],
    )
    return s3d.cut(ob, groove, slot)


def face_recess(ob, inner, outer, half_width, depth, lip, inset):
    outline = [
        (inner, half_width),
        (outer, half_width),
        (outer, half_width - depth),
        (outer - lip, half_width - depth),
        (outer - lip, half_width - inset),
        (inner + lip, half_width - inset),
        (inner + lip, half_width - depth),
        (inner, half_width - depth),
    ]
    tool = s3d.revolve("face recess", outline)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(ob, tool, twin)
