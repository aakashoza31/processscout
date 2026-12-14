import math

import sand3d as s3d


def key_alone():
    b0 = key_body()
    return s3d.assembly("key_alone", b0)


def key_body():
    return s3d.group(
        "key_body",
        s3d.transform(key("key"), x=0, y=0, z=1.05, rx=0, ry=0, rz=0),
    )


def key(name, w=29.87, h=40.8, t=2.1):
    stem_w = 8.9
    lower = -1.4
    shoulder = 8.0
    outline = s3d.poly(
        [
            (-stem_w / 2, -h / 2),
            (stem_w / 2, -h / 2),
            (stem_w / 2, lower),
            (w / 2, shoulder),
            (w / 2, h / 2),
            (-w / 2, h / 2),
            (-w / 2, shoulder),
            (-stem_w / 2, lower),
        ],
        fillet=1.5,
    )
    part = s3d.extrude(name, outline, t, both=True)
    opening = s3d.at(s3d.extrude("opening", s3d.rect(21.5, 5.2, r=0.8), t + 2, both=True), y=14.2)
    s3d.cut(part, opening)
    return part
