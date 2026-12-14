import math

import sand3d as s3d


def drive_shaft_alone():
    b0 = drive_shaft_body()
    return s3d.assembly("drive_shaft_alone", b0)


def drive_shaft_body():
    return s3d.group(
        "drive_shaft_body",
        s3d.transform(drive_shaft("drive_shaft"), x=0, y=0, z=69.85, rx=0, ry=0, rz=0),
    )


def drive_shaft(
    name,
    width=50,
    depth=91,
    height=139.7,
    shaft_d=30,
    hub_d=36,
    lower_h=29.7,
    collar_h=10,
    flange_h=30,
    groove=1.8,
    groove_d=73,
    sector_angle=50,
    bore_d=10,
):
    bottom = -height / 2
    flange_bottom = bottom + lower_h
    flange_top = flange_bottom + flange_h
    collar_top = flange_top + collar_h
    neck_top = collar_top + collar_h
    part = s3d.at(s3d.cylinder(name, shaft_d, lower_h), z=bottom)
    hub = s3d.at(s3d.cylinder("hub", hub_d, flange_h), z=flange_bottom)
    collar = s3d.at(s3d.cylinder("collar", width, collar_h), z=flange_top)
    neck = s3d.at(s3d.cylinder("neck", hub_d, collar_h), z=collar_top)
    upper = s3d.at(s3d.extrude("hex", s3d.polygon(6, shaft_d), height / 2 - neck_top), z=neck_top)
    wings = flange_sectors(depth / 2, groove_d / 2, groove, flange_h, sector_angle)
    wings = s3d.at(wings, z=flange_bottom)
    s3d.join(part, hub, collar, neck, upper, wings)
    cross_bore(part, bore_d, (neck_top + height / 2) / 2, shaft_d)
    return part


def cross_bore(part, diameter, z, shaft_d):
    return s3d.hole(part, diameter, on=s3d.Frame((0, -shaft_d / 2, z), (0, -1, 0)))


def flange_sectors(radius, groove_radius, groove, length, angle):
    mid = length / 2
    outline = s3d.poly(
        [
            (0, 0),
            (groove_radius - groove, 0),
            (groove_radius, groove),
            (groove_radius + groove, 0),
            (radius, 0),
            (radius, mid - groove),
            (radius - groove, mid),
            (radius, mid + groove),
            (radius, length),
            (groove_radius + groove, length),
            (groove_radius, length - groove),
            (groove_radius - groove, length),
            (0, length),
        ]
    )
    disc = s3d.revolve("grooved_flange", outline)
    sector = s3d.extrude(
        "sector",
        s3d.poly([(0, 0), s3d.arc(r=radius, start=90 - angle / 2, end=90 + angle / 2), (0, 0)]),
        length,
    )
    half = s3d.intersect(sector, disc)
    return s3d.join(half, s3d.transform(s3d.copy(half), mirror="y"))
