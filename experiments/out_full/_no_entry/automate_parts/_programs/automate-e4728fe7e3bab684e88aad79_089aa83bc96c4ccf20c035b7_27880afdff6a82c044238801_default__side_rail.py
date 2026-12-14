import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=468, rx=0, ry=0, rz=0),
    )


def side_rail(name, thickness=45, height=936, width=278.51, hole_d=22, pitch=160, slope=15):
    r = thickness / 2
    low_y = -width / 2 + r
    low_z = -height / 2 + r
    high_y = width / 2
    high_z = height / 2 - thickness
    a = math.radians(slope)
    left_low = (low_y - r * math.cos(a), low_z + r * math.sin(a))
    left_high = (high_y - thickness * math.cos(a), high_z + thickness * math.sin(a))
    right_low = (low_y + r * math.cos(a), low_z - r * math.sin(a))
    outline = s3d.poly(
        [
            left_low,
            left_high,
            s3d.arc(center=(high_y, high_z), r=thickness, start=180 - slope, end=90),
            (high_y, high_z),
            right_low,
            s3d.arc(center=(low_y, low_z), r=r, start=-slope, end=-180 - slope),
        ]
    )
    rail = s3d.extrude(name, outline, thickness, both=True)
    rail = drill_rail(rail, hole_d, pitch, a, (1.66, -3.59))
    return s3d.at(rail, rx=90, rz=90)


def drill_rail(rail, diameter, pitch, angle, centre):
    frames = s3d.grid(
        1, 5, 0, pitch, on=s3d.Frame((centre[0], centre[1], 0)).turn(rz=-math.degrees(angle))
    )
    return s3d.hole(rail, diameter, on=frames)
