import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=70, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    width=140,
    depth=85,
    height=140,
    bore_d=94,
    shaft_d=100,
    plate_t=12,
    rail_t=20,
    spine_t=10,
    front_depth=25,
    boss_length=55,
    mouth_r=5,
):
    front_y = depth / 2
    plate_front = front_y - front_depth
    plate_back = plate_front - plate_t
    rear_y = -depth / 2
    plate = s3d.extrude(name, s3d.rect(width, height), plate_t, both=True)
    plate = s3d.at(plate, rx=90, y=(plate_front + plate_back) / 2)
    s3d.hole(plate, bore_d + 2 * mouth_r, on=s3d.Frame((0, plate_front, 0), normal=(0, 1, 0)))
    spine = s3d.extrude("spine", s3d.rect(spine_t, front_depth), height, both=True)
    spine = s3d.at(spine, x=(width - spine_t) / 2, y=(plate_front + front_y) / 2)
    top = sloped_rail("upper_rail", width, height / 2, rail_t, plate_front, front_y, 30)
    bottom = sloped_rail("lower_rail", width, height / 2, rail_t, plate_front, front_y, 27.5)
    bottom = s3d.transform(bottom, mirror="z")
    boss = bore_neck(
        "neck", bore_d, shaft_d, rear_y, plate_back, plate_front, boss_length, spine_t, mouth_r
    )
    return s3d.join(plate, spine, top, bottom, boss)


def sloped_rail(name, width, top_z, thickness, back_y, front_y, slope):
    inner_z = top_z - thickness
    rise = thickness / 2
    end_y = back_y + rise / math.tan(math.radians(slope))
    profile = s3d.poly(
        [
            (back_y, top_z),
            (front_y, top_z),
            (front_y, inner_z),
            (end_y, inner_z),
            (back_y, inner_z + rise),
        ]
    )
    return s3d.extrude(
        name, profile, width, on=s3d.Frame((-width / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )


def bore_neck(name, bore_d, shaft_d, rear_y, plate_back, plate_front, length, taper_length, radius):
    inner = bore_d / 2
    outer = shaft_d / 2
    mouth = inner + radius
    cone_r = outer - taper_length * math.tan(math.radians(10))
    profile = s3d.poly(
        [
            (inner, rear_y),
            (cone_r, rear_y),
            (outer, rear_y + taper_length),
            (outer, plate_back),
            (mouth, plate_back),
            (mouth, plate_front),
            s3d.arc(center=(mouth, rear_y + length), r=radius, start=90, end=180),
            (inner, rear_y),
        ]
    )
    neck = s3d.revolve(name, profile)
    return s3d.at(neck, rx=-90)
