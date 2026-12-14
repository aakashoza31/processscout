import math

import sand3d as s3d


def linear_guide_rail_alone():
    b0 = linear_guide_rail_body()
    return s3d.assembly("linear_guide_rail_alone", b0)


def linear_guide_rail_body():
    return s3d.group(
        "linear_guide_rail_body",
        s3d.transform(linear_guide_rail("linear_guide_rail"), x=0, y=0, z=188.69, rx=0, ry=0, rz=0),
    )


def linear_guide_rail(
    name,
    length=2000.02,
    depth=152.5,
    height=377.37,
    beam_height=200,
    beam_depth=64,
    cover_length=875,
    cover_height=76,
    support_width=100,
    foot_thickness=15,
    foot_lift=21,
    bore_d=9,
):
    y_back = -depth / 2
    top = height / 2
    profile = s3d.poly(
        [
            (y_back, top - beam_height),
            (y_back + beam_depth, top - beam_height),
            (y_back + beam_depth, top - 8),
            (y_back + 44, top - 8),
            (y_back + 44, top),
            (y_back + 8, top),
            (y_back + 8, top - 8),
            (y_back, top - 15),
            (y_back + 14, top - 22),
            (y_back + 14, top - 29),
            (y_back, top - 29),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)
    covers = s3d.at(
        s3d.extrude("lower_cover", s3d.rect(cover_length, 85), cover_height, both=True),
        on=s3d.grid(2, 1, length / 2).move(
            y=y_back + 85 / 2, z=top - beam_height - cover_height / 2
        ),
    )
    s3d.join(rail, covers)
    add_supports(rail, length, depth, height, support_width, foot_thickness, foot_lift, bore_d)
    add_plates(rail, length, support_width, top, y_back + beam_depth)
    return rail


def add_plates(rail, length, width, top, back):
    plate_depth = 30
    plate_height = 175
    plate = s3d.extrude("mounting_plate", s3d.rect(width, plate_depth), plate_height, both=True)
    ends = s3d.at(
        plate,
        on=s3d.grid(2, 1, length - width).move(
            y=back + plate_depth / 2, z=top - 15 - plate_height / 2
        ),
    )
    center = s3d.at(
        s3d.extrude("center_plate", s3d.rect(width * 2, plate_depth), plate_height, both=True),
        y=back + plate_depth / 2,
        z=top - 15 - plate_height / 2,
    )
    s3d.join(rail, ends, center)


def add_supports(rail, length, depth, height, width, thickness, lift, bore_d):
    top = height / 2
    outline = s3d.poly(
        [
            (-depth / 2, -top + lift + thickness),
            (depth / 2, -top + lift + thickness),
            (depth / 2, top - 50),
            (depth / 2 - 35, top - 15),
            (-5, top - 15),
            (-5, -top + lift + thickness),
        ]
    )
    upright = s3d.at(s3d.extrude("upright", outline, width, both=True), rx=90, rz=90)
    opening_depth = depth - 68
    opening = s3d.at(
        s3d.extrude("opening", s3d.rect(width * 2, opening_depth, r=10), height - 150, both=True),
        y=-depth / 2 + opening_depth / 2,
        z=-top + lift + thickness + (height - 150) / 2,
    )
    s3d.cut(upright, opening)
    channels = s3d.at(
        s3d.extrude("web_relief", s3d.rect(30, 50), height - 100, both=True),
        on=s3d.grid(2, 1, width - 30).move(y=depth / 2 - 35, z=-15),
    )
    s3d.cut(upright, channels)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(width, depth), thickness), z=-top + lift)
    s3d.join(upright, foot)
    fasteners = s3d.at(
        s3d.cylinder("bolt", bore_d, lift + thickness * 2),
        on=s3d.grid(2, 2, width - bore_d * 2, depth - bore_d * 3).move(z=-top),
    )
    s3d.join(upright, fasteners)
    s3d.join(rail, s3d.at(upright, on=s3d.grid(4, 1, length / 4)))
