import math

import sand3d as s3d


def cup_cap_alone():
    b0 = cup_cap_body()
    return s3d.assembly("cup_cap_alone", b0)


def cup_cap_body():
    return s3d.group(
        "cup_cap_body",
        s3d.transform(cup_cap("cup_cap"), x=0, y=0, z=47.69, rx=0, ry=0, rz=0),
    )


def cup_cap(
    name,
    diameter=213.2,
    height=55,
    wall=5,
    bore_depth=50,
    lug_pitch=149.85,
    grip_d=30,
    grip_z=-32.5,
    lug_length=18.56,
):
    base_z = height / 2 - bore_depth + grip_d / 2
    base_z = -wall * 1.5
    cup = s3d.at(s3d.cylinder(name, diameter, height), z=base_z)
    s3d.fillet(cup, wall * 2, edges="bottom")
    cup = bore(cup, diameter - 2 * wall, bore_depth)
    grip = grip_rail(grip_d, lug_pitch + lug_length, grip_z, wall)
    support = s3d.extrude("support", s3d.rect(grip_d, lug_length, r=wall), -base_z - grip_z)
    supports = s3d.at(support, on=s3d.grid(1, 2, 0, lug_pitch), z=grip_z)
    return s3d.join(cup, grip, supports)


def bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, depth=depth, on=ob.face("top"))


def grip_rail(diameter, length, z, wall):
    r = diameter / 2
    outline = s3d.poly(
        [
            (-r, 0),
            s3d.arc(center=(0, 0), r=r, start=180, end=360),
            (r - wall, wall),
            (-r + wall, wall),
        ]
    )
    rail = s3d.extrude("grip", outline, length, both=True)
    inner = s3d.poly([(-r + wall, 0), s3d.arc(center=(0, 0), r=r - wall, start=180, end=360)])
    s3d.pocket(rail, inner)
    return s3d.at(rail, rx=90, z=z)
