import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def hinge_leaf(
    name,
    w=25,
    d=9,
    h=40,
    plate_w=14,
    plate_t=5,
    bevel=3,
    pin_d=3.5,
    mount_d=5,
    recess_d=8,
    recess_depth=2,
    mount_pitch=25,
):
    x0 = -w / 2
    x1 = x0 + plate_w
    front = d / 2 - plate_t
    plate_outline = s3d.poly(
        [(x0, d / 2), (x1, d / 2), (x1, front), (x0 + bevel, front), (x0, front + bevel)]
    )
    plate = s3d.extrude(name, plate_outline, h, both=True)
    plate = add_knuckles(plate, w, d, h, x1, bevel, pin_d, front)
    plate = mounting_bores(
        plate, x0 + plate_w / 2, front, mount_pitch, mount_d, recess_d, recess_depth
    )
    return plate


def add_knuckles(plate, w, d, h, root_x, bevel, pin_d, pin_y):
    outline = s3d.poly(
        [
            (root_x, d / 2),
            (w / 2 - bevel, d / 2),
            (w / 2, d / 2 - bevel),
            (w / 2, -d / 2 + bevel),
            (w / 2 - bevel, -d / 2),
            (root_x + bevel, -d / 2),
            (root_x, -d / 2 + bevel),
        ]
    )
    lug = s3d.extrude("knuckle", outline, h / 4)
    s3d.hole(lug, pin_d, on=((root_x + w / 2) / 2, pin_y))
    lugs = s3d.at(
        lug, on=s3d.grid(1, 2, 0, h / 2, on=s3d.Frame((0, 0, -h / 4), normal=(0, -1, 0))), rx=-90
    )
    return s3d.join(plate, lugs)


def mounting_bores(plate, x, y, pitch, diameter, recess, depth):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, 0), normal=(0, -1, 0)))
    return s3d.hole(plate, diameter, on=frames, cbore=(recess, depth))
