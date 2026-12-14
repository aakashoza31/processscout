import math

import sand3d as s3d


def lower_housing_alone():
    b0 = lower_housing_body()
    return s3d.assembly("lower_housing_alone", b0)


def lower_housing_body():
    return s3d.group(
        "lower_housing_body",
        s3d.transform(lower_housing("lower_housing"), x=0, y=0, z=14.29, rx=0, ry=0, rz=0),
    )


def lower_housing(
    name,
    w=146.05,
    d=139.7,
    h=28.58,
    wall=6.35,
    floor=3.18,
    bearing_d=31.75,
    port_d=19.05,
    screw_d=7.11,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=port_d - bearing_d / 2 + wall / 2), h, both=True)
    body = hollow(body, w, d, h, wall, floor)
    pedestal = s3d.at(
        s3d.extrude("bearing pedestal", s3d.rect(2 * wall, 8 * wall), h - floor), z=-h / 2 + floor
    )
    body = s3d.join(body, pedestal)
    body = bearing_seats(body, w, h, bearing_d)
    body = side_ports(body, w, wall, port_d)
    body = mounting_holes(body, w, d, h, screw_d, wall)
    return body


def hollow(body, w, d, h, wall, floor):
    cavity = s3d.at(
        s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=4 * wall), h - floor),
        z=-h / 2 + floor,
    )
    return s3d.cut(body, cavity)


def bearing_seats(body, w, h, diameter):
    return s3d.hole(body, diameter, on=s3d.Frame((w / 2, 0, h / 2), normal=(1, 0, 0)))


def side_ports(body, w, wall, diameter):
    frames = s3d.grid(2, 1, 8 * wall, on=s3d.Frame((w / 2, 0, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, depth=wall, on=frames)


def mounting_holes(body, w, d, h, diameter, wall):
    frames = s3d.grid(
        2, 2, w - 2 * (wall + wall / 5), d - 2 * (wall + wall / 5), on=s3d.Frame((0, 0, h / 2))
    )
    return s3d.hole(body, diameter, on=frames)
