import math

import sand3d as s3d


def three_knuckle_leaf_alone():
    b0 = three_knuckle_leaf_body()
    return s3d.assembly("three_knuckle_leaf_alone", b0)


def three_knuckle_leaf_body():
    return s3d.group(
        "three_knuckle_leaf_body",
        s3d.transform(
            three_knuckle_leaf("three_knuckle_leaf"), x=0, y=0, z=22.19, rx=0, ry=0, rz=0
        ),
    )


def three_knuckle_leaf(
    name,
    w=170,
    length=292,
    outer_d=41,
    bore_d=25,
    thickness=8,
    knuckle_length=54.4,
    axis_x=-63.66,
    edge_x=85.84,
    leaf_left=-39.16,
    pitch=116.8,
    hole_d=24,
    sink_d=32,
    hole_x=27.84,
    middle_x=55.84,
    hole_pitch=116,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(edge_x - leaf_left, length), thickness, both=True),
        x=(edge_x + leaf_left) / 2,
        z=-9,
    )
    curl = curled_section(outer_d, bore_d, thickness, leaf_left - axis_x, knuckle_length)
    curl = s3d.at(curl, rx=90, x=axis_x)
    s3d.join(plate, s3d.at(curl, on=s3d.grid(1, 3, 0, pitch)))
    mounting_holes(plate, hole_d, sink_d, thickness, hole_x, middle_x, hole_pitch)
    return plate


def curled_section(outer_d, bore_d, t, reach, length):
    ro = outer_d / 2
    ri = bore_d / 2
    a = math.radians(75)
    b = math.radians(25)
    c = math.radians(15)
    profile = s3d.poly(
        [
            (reach, -5),
            (ri * math.cos(a), -ri * math.sin(a)),
            s3d.arc(center=(0, 0), r=ri, start=285, end=-25),
            (ro * math.cos(c), -ro * math.sin(c)),
            s3d.arc(center=(0, 0), r=ro, start=-15, end=285),
            (reach, -5 - t),
        ]
    )
    return s3d.extrude("curl", profile, length, both=True)


def mounting_holes(ob, d, sd, t, x, mx, pitch):
    angle = 2 * math.degrees(math.atan((sd - d) / (2 * t)))
    s3d.hole(ob, d, csk=(sd, angle), on=s3d.grid(1, 2, 0, 2 * pitch, on=s3d.Frame((x, 0, -5))))
    s3d.hole(ob, d, csk=(sd, angle), on=s3d.Frame((mx, 0, -5)))
