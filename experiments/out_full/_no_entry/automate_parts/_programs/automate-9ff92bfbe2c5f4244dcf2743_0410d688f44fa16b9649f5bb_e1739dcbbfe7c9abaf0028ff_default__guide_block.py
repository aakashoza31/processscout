import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=6.25, rx=0, ry=0, rz=0),
    )


def guide_block(
    name, w=15, d=15, h=12.5, bore_d=5, corner=4.4, land_h=1.5, land_w=4.4, slope_run=0.9
):
    shoulder_z = h / 2 - land_h
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, chamfer=corner), h - land_h), z=-h / 2)
    land = guide_land(land_w, slope_run, land_h, d)
    land = s3d.at(land, z=shoulder_z)
    base = s3d.join(base, land)
    base = blind_bore(base, bore_d, h - land_h)
    return base


def guide_land(width, run, height, length):
    profile = s3d.poly(
        [(-width / 2 - run, 0), (width / 2 + run, 0), (width / 2, height), (-width / 2, height)]
    )
    land = s3d.extrude("guide_land", profile, length, both=True)
    return s3d.at(land, rx=90)


def blind_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.bbox(ob, "-Z"))
