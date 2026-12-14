import math

import sand3d as s3d


def key_fob_housing_alone():
    b0 = key_fob_housing_body()
    return s3d.assembly("key_fob_housing_alone", b0)


def key_fob_housing_body():
    return s3d.group(
        "key_fob_housing_body",
        s3d.transform(key_fob_housing("key_fob_housing"), x=0, y=0, z=5.25, rx=0, ry=0, rz=0),
    )


def key_fob_housing(
    name,
    diameter=28.28,
    depth=35.44,
    height=10.49,
    wall=1.35,
    floor_t=1,
    floor_z=-2.72,
    rim_z=4.63,
    strap_t=2,
    opening=8.2,
):
    floor = s3d.at(s3d.extrude(name, s3d.circle(diameter), floor_t), z=floor_z)
    rim = s3d.revolve(
        "rim",
        s3d.poly(
            [
                (diameter / 2, floor_z),
                (diameter / 2, -0.47),
                (diameter / 2 - 0.3, 0),
                (diameter / 2, 0.5),
                (diameter / 2, rim_z),
                (diameter / 2 - wall, rim_z),
                (diameter / 2 - wall, floor_z + floor_t),
            ]
        ),
    )
    s3d.join(floor, rim)
    s3d.cut(
        floor,
        s3d.at(s3d.extrude("opening", s3d.rect(wall * 4, opening), height), x=diameter / 2, z=1.88),
    )
    strap = strap_end(depth, height, strap_t, diameter)
    s3d.join(floor, strap, s3d.transform(s3d.copy(strap), mirror="y"))
    ribs = s3d.extrude("ribs", s3d.rect(wall / 2, wall), height / 2 - floor_z - floor_t)
    ribs = s3d.at(ribs, on=s3d.ring(3, diameter / 2 - wall, start=60), z=floor_z + floor_t)
    s3d.join(floor, ribs)
    s3d.hole(floor, 1.5, on=s3d.local(floor, 0, -diameter / 2, 2.7, 90, 0, 0), depth=wall * 2)
    return floor


def strap_end(depth, height, t, diameter):
    bar = s3d.at(
        s3d.wire("bar", s3d.arc(r=(depth - t) / 2, start=55, end=125), t), z=-(height - t) / 2
    )
    side = s3d.wire("attachment", [(diameter / 2 - 2, 7, -2.5), (9.7, 14, -(height - t) / 2)], t)
    s3d.join(bar, side, s3d.transform(s3d.copy(side), mirror="x"))
    return bar
