import math

import sand3d as s3d


def right_bearing_block_alone():
    b0 = right_bearing_block_body()
    return s3d.assembly("right_bearing_block_alone", b0)


def right_bearing_block_body():
    return s3d.group(
        "right_bearing_block_body",
        s3d.transform(
            right_bearing_block("right_bearing_block"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0
        ),
    )


def right_bearing_block(
    name,
    w=24.5,
    length=109.4,
    h=65,
    bore=38.6,
    axis_z=8,
    rear_land=6,
    front_land=10,
    front_bore=21,
    rear_bore=18.5,
    rear_flat=8.2,
    relief_depth=3.3,
    relief_bottom=5,
    relief_top=18.5,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, -h / 2 + relief_bottom),
            (w / 2 - relief_depth, -h / 2 + relief_bottom),
            (w / 2 - relief_depth, -h / 2 + relief_top),
            (w / 2, -h / 2 + relief_top),
            (w / 2, axis_z),
            s3d.arc(center=(-w / 2, axis_z), r=w, start=0, end=90),
            (-w / 2, -h / 2),
        ]
    )
    block = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    bearing_bore(
        block, bore, length - rear_land - front_land, -w / 2, length / 2 - front_land, axis_z
    )
    bearing_bore(block, front_bore, front_land, -w / 2, length / 2, axis_z)
    rear_recess(block, rear_bore, rear_land, rear_flat, -w / 2, -length / 2, axis_z)
    return block


def bearing_bore(block, diameter, depth, x, y, z):
    return s3d.hole(block, diameter, depth=depth, on=s3d.Frame((x, y, z), normal=(0, 1, 0)))


def rear_recess(block, diameter, depth, flat, x, y, z):
    radius = diameter / 2
    angle = math.degrees(math.acos(flat / radius))
    rise = math.sqrt(radius * radius - flat * flat)
    profile = s3d.poly(
        [
            (0, -radius),
            s3d.arc(center=(0, 0), r=radius, start=270, end=360 - angle),
            (flat, rise),
            s3d.arc(center=(0, 0), r=radius, start=angle, end=90),
            (0, -radius),
        ]
    )
    return s3d.pocket(block, profile, depth=depth, on=s3d.Frame((x, y, z), normal=(0, -1, 0)))
