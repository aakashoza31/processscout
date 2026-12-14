import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=69.85, rx=0, ry=0, rz=0),
    )


def mounting_base(name, w=355.6, t=6.35, h=139.7):
    side = 127
    shoulder = 63.5
    neck = 12.7
    low = 38.1
    high = 44.45
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    plate = s3d.at(plate, rx=90)
    outline = [
        (-side, -low),
        (-side, low),
        (-shoulder, low),
        (-shoulder, high),
        (shoulder, high),
        (shoulder, low),
        (side, low),
        (side, -low),
        (shoulder, -low),
        (shoulder, -high),
        (neck, -high),
        (neck, -low),
        (-neck, -low),
        (-neck, -high),
        (-shoulder, -high),
        (-shoulder, -low),
    ]
    opening = s3d.extrude("opening", s3d.poly(outline), t * 2, both=True)
    opening = s3d.at(opening, rx=90)
    return s3d.cut(plate, opening)
