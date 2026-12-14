import math

import sand3d as s3d


def selector_plate_alone():
    b0 = selector_plate_body()
    return s3d.assembly("selector_plate_alone", b0)


def selector_plate_body():
    return s3d.group(
        "selector_plate_body",
        s3d.transform(selector_plate("selector_plate"), x=0, y=0, z=7.7, rx=0, ry=0, rz=0),
    )


def selector_plate(name, w=25, d=32.05, h=15.4):
    cap_t = 2.4
    stem_d = 20
    stem_h = h - cap_t
    cap = s3d.extrude(name, s3d.rect(w, d, r=3.5), cap_t, both=True)
    cap = s3d.at(cap, z=6.5)
    stem = s3d.extrude("stem", s3d.circle(stem_d), stem_h, both=True)
    stem = s3d.at(stem, z=-1.2)
    s3d.join(cap, stem)
    return cap
