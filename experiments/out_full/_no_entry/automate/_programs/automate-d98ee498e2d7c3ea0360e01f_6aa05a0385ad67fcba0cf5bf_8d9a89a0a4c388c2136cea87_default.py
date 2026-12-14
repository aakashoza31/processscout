import math
import sand3d as s3d


def key_fob():
    housing = housing_body()
    battery_carrier = battery_holder(housing, "battery_carrier", x=6.66, y=-8.52, z=3.54)
    return s3d.assembly("key_fob", housing, battery_carrier)


def battery_holder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    battery = s3d.at(battery_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", battery, frame, kind="continuous")
    return battery


def housing_body():
    key_fob_housing("key_fob_housing")
    return s3d.group("housing", s3d.transform(key_fob_housing("housing_piece"), x=-0.05, y=-0.01, z=5.25))


def battery_carrier_body(name):
    piece = s3d.transform(battery(f"{name}_piece"), x=-7.97, y=8.48, z=2.55)
    return s3d.group(name, piece)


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
    radius = diameter / 2
    floor = s3d.revolve(
        name,
        s3d.poly([(0, floor_z), (radius - wall / 2, floor_z), (radius, floor_z + floor_t), (0, floor_z + floor_t)]),
    )
    rim = s3d.revolve(
        "rim",
        s3d.poly(
            [
                (radius, floor_z + floor_t),
                (radius, -0.47),
                (radius - 0.3, 0),
                (radius, 0.5),
                (radius - 0.15, rim_z),
                (radius - wall, rim_z),
                (radius - wall - 0.25, floor_z + floor_t),
            ]
        ),
    )
    s3d.join(floor, rim)
    s3d.cut(floor, s3d.at(s3d.extrude("opening", s3d.rect(wall * 4, opening), height), x=radius, z=1.88))
    strap = strap_end(depth, height, strap_t, diameter)
    s3d.join(floor, strap, s3d.transform(s3d.copy(strap), mirror="y"))
    ribs = s3d.extrude("ribs", s3d.rect(wall / 2, wall), height / 2 - floor_z - floor_t)
    ribs = s3d.at(ribs, on=s3d.ring(3, radius - wall, start=60), z=floor_z + floor_t)
    s3d.join(floor, ribs)
    s3d.hole(floor, 1.5, on=s3d.local(floor, 0, radius, 2.7, -90, 0, 0), depth=wall * 2)
    retainer = s3d.at(
        s3d.extrude(
            "retainer",
            s3d.stroke(s3d.arc(center=(8.33, 1), r=(10 + opening) / 4, start=90, end=190), (10 - opening) / 2),
            1.25,
        ),
        z=floor_z + floor_t,
    )
    pads = s3d.at(s3d.extrude("pads", s3d.rect(4, wall / 2), 1.25), on=s3d.grid(1, 2, 0, 20), z=floor_z + floor_t)
    s3d.join(floor, retainer, pads)
    return floor


def strap_end(depth, height, t, diameter):
    bar = s3d.at(s3d.wire("bar", s3d.arc(r=(depth - t) / 2, start=55, end=125), t), z=-(height - t) / 2)
    side = s3d.wire("attachment", [(diameter / 2 - 2, 7, -2.5), (9.7, 14, -(height - t) / 2)], t)
    s3d.join(bar, side, s3d.transform(s3d.copy(side), mirror="x"))
    return bar


def battery(name, width=11, depth=20.5, height=5.1, ledge=4, base_height=1.5, rotation=15):
    base = s3d.extrude(name, s3d.rect(width, depth), base_height, both=True)
    base = s3d.transform(base, z=(base_height - height) / 2)
    upper = s3d.extrude("upper", s3d.rect(width, depth - ledge), height - base_height, both=True)
    upper = s3d.transform(upper, y=-ledge / 2, z=base_height / 2)
    return s3d.transform(s3d.join(base, upper), rz=rotation)
