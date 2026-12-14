import math

import sand3d as s3d


def twin_plate_link_alone():
    b0 = twin_plate_link_body()
    return s3d.assembly("twin_plate_link_alone", b0)


def twin_plate_link_body():
    return s3d.group(
        "twin_plate_link_body",
        s3d.transform(twin_plate_link("twin_plate_link"), x=0, y=0, z=62.38, rx=0, ry=0, rz=0),
    )


def twin_plate_link(name, w=50.8, d=50.8, h=124.76, shaft_d=9.53):
    plate_t = h / 2 - w
    lower = s3d.at(s3d.box(name, w, d, plate_t), z=-h / 2)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    upper = s3d.transform(upper, z=-w / 2)
    rod = s3d.extrude("shaft", s3d.circle(shaft_d), h, both=True)
    return s3d.join(lower, upper, rod)
