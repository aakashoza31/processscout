import sand3d as s3d
import math


def piston_pump():
    barrel = barrel_body()
    part_a_body = piston(barrel, "part_a_body", x=-0.02, y=0.01, z=22.92, rx=180)
    return s3d.assembly("piston_pump", barrel, part_a_body)


def piston(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(part_a_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_a_body, frame, kind="prismatic", range=(0, 22.8))
    return part_a_body


def barrel_body():
    cylinder_barrel_piece = s3d.transform(cylinder_barrel("barrel_cylinder_barrel"), x=-0.02, y=0.01, z=40.03)
    return s3d.group("barrel", cylinder_barrel_piece)


def part_a_body_fn(name):
    part_a_body_piece = s3d.transform(part_a(f"{name}_piece"), z=-30)
    return s3d.group(name, part_a_body_piece)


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
        s3d.extrude("rib_tip", s3d.circle(thickness), length, both=True), on=s3d.ring(count, radius, start=90)
    )
    s3d.join(core, arms, tips)


def cylinder_barrel(name):
    ob = s3d.extrude(name, s3d.circle(18.0), 80.0, both=True)
    s3d.hole(ob, 15.0)
    return s3d.at(ob)
