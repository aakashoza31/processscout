import math

import sand3d as s3d


def inner_race_alone():
    b0 = inner_race_body()
    return s3d.assembly("inner_race_alone", b0)


def inner_race_body():
    return s3d.group(
        "inner_race_body",
        s3d.transform(inner_race("inner_race"), x=0, y=0, z=300, rx=0, ry=0, rz=0),
    )


def inner_race(name, width=1000, length=400, height=600, inner_d=900, end_d=783.55):
    outer_r = width / 2
    inner_r = inner_d / 2
    centre_z = height / 2 - outer_r
    tip_z = -height / 2
    tip_x = math.sqrt(inner_r**2 - (tip_z - centre_z) ** 2)
    outline = race_outline(outer_r, inner_r, centre_z, tip_x, tip_z, end_d / 2)
    race = s3d.extrude(name, outline, length, both=True)
    return s3d.at(race, rx=90)


def race_outline(outer_r, inner_r, centre_z, tip_x, tip_z, end_r):
    dx = tip_x - outer_r
    dz = tip_z - centre_z
    chord = math.hypot(dx, dz)
    rise = math.sqrt(end_r**2 - chord**2 / 4)
    cx = (outer_r + tip_x) / 2 + dz * rise / chord
    cz = (centre_z + tip_z) / 2 - dx * rise / chord
    a = math.degrees(math.atan2(centre_z - cz, outer_r - cx))
    b = math.degrees(math.atan2(tip_z - cz, tip_x - cx))
    tip_angle = math.degrees(math.atan2(tip_z - centre_z, tip_x))
    return s3d.poly(
        [
            s3d.arc(center=(0, centre_z), r=outer_r, start=0, end=180),
            s3d.arc(center=(-cx, cz), r=end_r, start=180 - a, end=180 - b),
            s3d.arc(center=(0, centre_z), r=inner_r, start=180 - tip_angle, end=tip_angle),
            s3d.arc(center=(cx, cz), r=end_r, start=b, end=a),
        ]
    )
