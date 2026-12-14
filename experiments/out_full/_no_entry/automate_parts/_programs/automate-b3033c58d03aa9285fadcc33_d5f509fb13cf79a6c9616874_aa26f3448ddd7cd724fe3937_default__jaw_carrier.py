import math

import sand3d as s3d


def jaw_carrier_alone():
    b0 = jaw_carrier_body()
    return s3d.assembly("jaw_carrier_alone", b0)


def jaw_carrier_body():
    return s3d.group(
        "jaw_carrier_body",
        s3d.transform(jaw_carrier("jaw_carrier"), x=0, y=0, z=6.43, rx=0, ry=0, rz=0),
    )


def jaw_carrier(
    name,
    w=48.92,
    d=47.93,
    t=12.7,
    hub=19.05,
    boss_d=9.75,
    bolt_d=6.5,
    pitch=17.5,
    cy=1.51,
    rail_w=11,
    wall=2,
    end_y=-23.89,
    cross_y=-17.39,
    web=3,
    scallop_d=12.7,
):
    bottom = -t / 2
    plate = s3d.at(s3d.cylinder(name, 2 * pitch, web), z=bottom)
    bosses = s3d.at(
        s3d.cylinder("bolt_boss", boss_d, 2 * web), on=s3d.ring(3, pitch, start=90), z=bottom
    )
    s3d.join(plate, bosses)
    jaw = make_channel(rail_w, wall, t, end_y - cy, cross_y - cy, bottom, web - wall)
    s3d.join(plate, s3d.at(jaw, on=s3d.ring(3, 0)))
    clear_channel(plate, rail_w - 2 * wall, cross_y - cy + wall / 2, t, web - wall)
    s3d.hole(plate, hub)
    s3d.hole(plate, bolt_d, on=s3d.ring(3, pitch, start=90))
    scallop_base(plate, scallop_d, cy, bottom, web + 1)
    return s3d.transform(plate, y=cy)


def make_channel(width, wall, height, end_y, cross_y, bottom, floor):
    length = -end_y
    root = s3d.extrude("channel", s3d.rect(width, wall), floor, both=True)
    channel = s3d.at(
        s3d.extrude("rails", s3d.rect(width, length, r=floor / 2), height), y=end_y / 2, z=bottom
    )
    recess = s3d.at(
        s3d.box("open_channel", width - 2 * wall, length, height),
        y=end_y / 2 + wall,
        z=bottom + floor,
    )
    s3d.cut(channel, recess)
    bar = s3d.at(s3d.box("crossbar", width - 2 * wall, wall, height), y=cross_y, z=bottom)
    s3d.join(root, channel, bar)
    for radial_y in (end_y + wall / 2, cross_y):
        s3d.hole(
            root, 5.75, on=s3d.Frame((0, radial_y + wall / 2, 0.35), normal=(0, 1, 0)), depth=wall
        )
    return root


def clear_channel(part, width, inner_y, height, floor):
    s3d.pocket(
        part,
        s3d.rect(width, -inner_y),
        depth=height - floor,
        on=s3d.ring(3, 0).move(y=inner_y / 2, z=height / 2),
    )


def scallop_base(part, diameter, cy, bottom, depth):
    sx = 11.85
    sy = -17.96 - cy
    radius = math.hypot(sx, sy)
    angle = math.degrees(math.atan2(sy, sx))
    s3d.hole(
        part,
        diameter,
        on=s3d.ring(3, radius, start=angle, on=s3d.Frame((0, 0, bottom + depth))),
        depth=depth,
    )
    s3d.hole(
        part,
        diameter,
        on=s3d.ring(3, radius, start=180 - angle, on=s3d.Frame((0, 0, bottom + depth))),
        depth=depth,
    )
