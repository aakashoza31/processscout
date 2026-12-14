import math

import sand3d as s3d


def electronics_plate_alone():
    b0 = electronics_plate_body()
    return s3d.assembly("electronics_plate_alone", b0)


def electronics_plate_body():
    return s3d.group(
        "electronics_plate_body",
        s3d.transform(electronics_plate("electronics_plate"), x=0, y=0, z=4.5, rx=0, ry=0, rz=0),
    )


def electronics_plate(
    name, w=65, d=36.5, h=9, base_t=4, top_z=2.5, inset=4.5, edge=0.45, pin_d=3.5, pin_h=2, hole_d=2
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, chamfer=inset), base_t), z=-h / 2)
    flange = s3d.at(s3d.extrude("flange", s3d.rect(w, d, r=edge), 1.4), z=-1.9)
    main = s3d.at(s3d.extrude("cover", s3d.rect(w - 2 * inset, d - 2 * edge), top_z + 0.5), z=-0.5)
    plate = s3d.join(plate, flange, main)
    plate = corner_holes(plate, w, d, h, hole_d)
    plate = end_lugs(plate, w, top_z)
    pins = s3d.at(
        s3d.cylinder("pin", pin_d, pin_h), on=s3d.grid(2, 1, w / 2), x=2, y=-14.05, z=top_z
    )
    plate = s3d.join(plate, pins)
    bump = s3d.at(s3d.extrude("pad", s3d.rect(10, 16, r=2.5), 1.3), x=18.75, z=top_z)
    return s3d.join(plate, bump)


def corner_holes(plate, w, d, h, diameter):
    return s3d.hole(
        plate, diameter, on=s3d.grid(2, 2, w - 3.7, d - 3.7, on=s3d.Frame((0, 0, -h / 2)))
    )


def end_lugs(plate, w, top_z):
    lug = s3d.extrude("lug", s3d.rect(3.7, 8.5), top_z + 0.5)
    lugs = s3d.at(lug, on=s3d.grid(2, 2, w - 3.7, 16), z=-0.5)
    return s3d.join(plate, lugs)
