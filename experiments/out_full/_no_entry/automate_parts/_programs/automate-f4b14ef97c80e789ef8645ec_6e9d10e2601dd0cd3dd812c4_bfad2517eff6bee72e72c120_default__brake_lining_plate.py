import math

import sand3d as s3d


def brake_lining_plate_alone():
    b0 = brake_lining_plate_body()
    return s3d.assembly("brake_lining_plate_alone", b0)


def brake_lining_plate_body():
    return s3d.group(
        "brake_lining_plate_body",
        s3d.transform(brake_lining_plate("brake_lining_plate"), x=0, y=0, z=78.9, rx=0, ry=0, rz=0),
    )


def brake_lining_plate(
    name,
    width=51.36,
    depth=32,
    height=157.8,
    radius=90,
    wall=1.5,
    sweep=120,
    axis_x=-66.7,
    axis_z=1.83,
    hole_d=7.5,
    hole_x=-2.7,
    rib_radius=32,
    rib_depth=4,
    end_shift=-2,
):
    plate = curved_band(name, radius, wall, depth, sweep, -sweep / 2 + end_shift, axis_x, axis_z)
    plate = s3d.hole(plate, hole_d, on=(hole_x, 0))
    middle = curved_band("middle_rib", 0, rib_radius, rib_depth, 60, 150, 52.3, axis_z)
    top = curved_band("top_rib", 0, rib_radius, rib_depth, 40, 210, 12.82, 91.7)
    bottom = curved_band("bottom_rib", 0, rib_radius, rib_depth, 50, 100, 6.57, -91.94)
    ribs = s3d.join(middle, top, bottom)
    limit = curved_band(
        "limit", 0, radius + wall, depth, sweep, -sweep / 2 + end_shift, axis_x, axis_z
    )
    ribs = s3d.intersect(ribs, limit)
    ribs = s3d.transform(ribs, y=(depth - rib_depth) / 2)
    partner = s3d.transform(s3d.copy(ribs), mirror="y")
    return s3d.join(plate, ribs, partner)


def curved_band(name, radius, wall, depth, sweep, start, x, z):
    profile = [
        (radius, -depth / 2),
        (radius + wall, -depth / 2),
        (radius + wall, depth / 2),
        (radius, depth / 2),
    ]
    band = s3d.revolve(name, profile, angle=sweep)
    band = s3d.transform(band, rz=start)
    band = s3d.transform(band, rx=90)
    return s3d.transform(band, x=x, z=z)
