import math

import sand3d as s3d


def bearing_housing_alone():
    b0 = bearing_housing_body()
    return s3d.assembly("bearing_housing_alone", b0)


def bearing_housing_body():
    return s3d.group(
        "bearing_housing_body",
        s3d.transform(bearing_housing("bearing_housing"), x=0, y=0, z=30.34, rx=0, ry=0, rz=0),
    )


def bearing_housing(
    name,
    width=35,
    depth=19.1,
    height=60.69,
    upper_width=33.06,
    shoulder_z=2.33,
    mount_pitch=16.12,
    mount_z=16.13,
    mount_d=6,
    bearing_z=-14.35,
    bearing_d=24,
    bore_d=10,
    seat_depth=12,
):
    lower = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth), height / 2 + shoulder_z), z=-height / 2
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(upper_width, depth), height / 2 - shoulder_z), z=shoulder_z
    )
    housing = s3d.join(lower, upper)
    housing = mounting_holes(housing, depth, mount_pitch, mount_z, mount_d)
    return bearing_seat(housing, depth, bearing_z, bearing_d, bore_d, seat_depth)


def mounting_holes(ob, depth, pitch, z, diameter):
    frame = s3d.Frame((0, -depth / 2, z), (0, -1, 0))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def bearing_seat(ob, depth, z, diameter, bore, seat_depth):
    frame = s3d.Frame((0, -depth / 2, z), (0, -1, 0))
    return s3d.hole(ob, bore, on=frame, cbore=(diameter, seat_depth))
