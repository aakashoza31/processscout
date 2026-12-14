import math

import sand3d as s3d


def backing_plate_alone():
    b0 = backing_plate_body()
    return s3d.assembly("backing_plate_alone", b0)


def backing_plate_body():
    return s3d.group(
        "backing_plate_body",
        s3d.transform(backing_plate("backing_plate"), x=0, y=0, z=200, rx=0, ry=0, rz=0),
    )


def backing_plate(name, w=200, d=40, h=400, wall=10, floor=5):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + 2 * wall, -d / 2),
            (-w / 2 + 2 * wall, -d / 2 + wall),
            (-w / 2 + wall, -d / 2 + wall),
            (-w / 2 + wall, 0),
            (w / 2 - wall, 0),
            (w / 2 - wall, -d / 2 + wall),
            (w / 2 - 2 * wall, -d / 2 + wall),
            (w / 2 - 2 * wall, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    plate = s3d.extrude(name, profile, h, both=True)
    return close_bottom(plate, w, d, h, floor)


def close_bottom(plate, w, d, h, thickness):
    bottom = s3d.at(s3d.box("bottom", w, d, thickness), z=-h / 2)
    return s3d.join(plate, bottom)
