import math

import sand3d as s3d


def hinge_plate_alone():
    b0 = hinge_plate_body()
    return s3d.assembly("hinge_plate_alone", b0)


def hinge_plate_body():
    return s3d.group(
        "hinge_plate_body",
        s3d.transform(hinge_plate("hinge_plate"), x=0, y=0, z=12.91, rx=0, ry=0, rz=0),
    )


def hinge_plate(
    name,
    width=40,
    length=80,
    thickness=5,
    leaf_width=20,
    leaf_t=2.5,
    pin_d=5,
    mount_d=4,
    mount_x=16,
    mount_y=20,
    pin_z=2.09,
):
    bottom = pin_z - leaf_width / 2 - thickness
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, length), thickness), z=bottom)
    s3d.hole(plate, mount_d, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
    leaf = hinge_leaf(leaf_width, leaf_t, pin_d, pin_z)
    half = s3d.at(leaf, on=s3d.grid(1, 3, 0, 2 * leaf_t), y=length / 4 - leaf_t / 2)
    # The matching bank is reflected across the centre of the plate.
    bank = s3d.join(half[0], half[1:])
    twin = s3d.transform(s3d.copy(bank), mirror="y")
    return s3d.join(plate, bank, twin)


def hinge_leaf(width, thickness, pin_d, pin_z):
    r = width / 2
    outline = s3d.poly(
        [(-r, -r), (r, -r), (r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=180), (-r, -r)]
    )
    leaf = s3d.at(s3d.extrude("leaf", outline, thickness, both=True), rx=90, z=pin_z)
    s3d.hole(leaf, pin_d, on=s3d.Frame((0, 0, pin_z), normal=(0, 1, 0)))
    return leaf
