import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=30.09, rx=0, ry=0, rz=0),
    )


def part_a(name, length=60, collar_d=15, collar_h=10.5, spoke_d=1.5, hub_d=6, count=6):
    spoke_length = length - 2 * collar_h
    shoulder = (collar_d - hub_d) / 2
    core = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -length / 2),
                (collar_d / 2, -length / 2),
                (collar_d / 2, -spoke_length / 2),
                (hub_d / 2, -spoke_length / 2 + shoulder),
                (hub_d / 2, spoke_length / 2 - shoulder),
                (collar_d / 2, spoke_length / 2),
                (collar_d / 2, length / 2),
                (0, length / 2),
            ]
        ),
    )
    add_ribs(core, spoke_d, spoke_length, hub_d, collar_d, count)
    return core


def add_ribs(core, thickness, length, hub_d, outer_d, count):
    radius = (outer_d - thickness) / 2
    root = hub_d / 2 - thickness
    reach = radius - root
    frames = s3d.ring(count, (radius + root) / 2, start=90)
    arms = s3d.at(s3d.extrude("rib", s3d.rect(reach, thickness), length, both=True), on=frames)
    tips = s3d.at(
        s3d.extrude("rib_tip", s3d.circle(thickness), length, both=True),
        on=s3d.ring(count, radius, start=90),
    )
    s3d.join(core, arms, tips)
