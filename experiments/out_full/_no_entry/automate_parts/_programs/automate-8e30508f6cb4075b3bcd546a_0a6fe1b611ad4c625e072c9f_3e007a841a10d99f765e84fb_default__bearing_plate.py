import math

import sand3d as s3d


def bearing_plate_alone():
    b0 = bearing_plate_body()
    return s3d.assembly("bearing_plate_alone", b0)


def bearing_plate_body():
    return s3d.group(
        "bearing_plate_body",
        s3d.transform(bearing_plate("bearing_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def bearing_plate(
    name,
    length=76.2,
    width=25.4,
    plate_t=6.35,
    boss_d=22.23,
    boss_h=6.35,
    hole_d=6.35,
    hole_pitch=55.58,
    center_d=9.53,
    socket_flat=14.66,
    roof=3.18,
    fillet_r=0.79,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, width), plate_t), z=-plate_t)
    boss = s3d.cylinder("boss", boss_d, boss_h)
    plate = s3d.join(plate, boss)
    plate = mounting_holes(plate, hole_d, hole_pitch)
    plate = s3d.hole(plate, center_d)
    plate = underside_socket(plate, socket_flat, plate_t + roof)
    return plate


def mounting_holes(plate, diameter, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch))


def underside_socket(plate, across_flats, depth):
    return s3d.pocket(
        plate,
        s3d.polygon(6, across_flats / math.cos(math.radians(30))),
        depth=depth,
        on=s3d.bbox(plate, "-Z"),
    )
