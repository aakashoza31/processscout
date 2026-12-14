import math

import sand3d as s3d


def end_bracket_alone():
    b0 = end_bracket_body()
    return s3d.assembly("end_bracket_alone", b0)


def end_bracket_body():
    return s3d.group(
        "end_bracket_body",
        s3d.transform(end_bracket("end_bracket"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def end_bracket(
    name,
    w=30,
    d=25,
    h=12,
    bore=4,
    front_bore=7.44,
    top_bore=8.5,
    wall=2.5,
    slot_h=7,
    pitch=18,
    rear_land=9,
):
    radius = w / 2
    shoulder = d / 2 - radius
    outline = s3d.poly(
        [
            (-radius, -d / 2),
            (radius, -d / 2),
            (radius, shoulder),
            s3d.arc((0, shoulder), radius, start=0, end=180),
            (-radius, -d / 2),
        ]
    )
    plate = s3d.extrude(name, outline, h, both=True)
    plate = rear_relief(plate, w, d, slot_h, wall, pitch, rear_land, front_bore, top_bore)
    s3d.hole(
        plate,
        bore,
        depth=d / 2 - wall,
        on=s3d.grid(2, 1, pitch).move(y=-d / 2 + wall * 2).turn(rx=90),
    )
    s3d.hole(plate, front_bore, depth=14.04, on=s3d.grid(2, 1, pitch).move(y=4.52).turn(rx=90))
    s3d.hole(plate, top_bore, depth=h - wall + 0.5, on=s3d.local(plate, 0, d / 4, h / 2))
    return plate


def rear_relief(plate, w, d, height, wall, pitch, land_d, front_d, top_d):
    tool = s3d.extrude("relief", s3d.rect(w - 2 * wall, d), height, both=True)
    rear_length = d / 2 - wall * 2
    rear = s3d.at(
        s3d.extrude("rear lands", s3d.circle(land_d), rear_length, both=True),
        on=s3d.grid(2, 1, pitch),
        y=-d / 2 + rear_length / 2,
        rx=90,
    )
    front_length = d - rear_length
    front = s3d.at(
        s3d.extrude("front lands", s3d.circle(front_d + 2 * wall), front_length, both=True),
        on=s3d.grid(2, 1, pitch),
        y=-d / 2 + rear_length + front_length / 2,
        rx=90,
    )
    center = s3d.at(
        s3d.extrude("center land", s3d.circle(top_d + 2 * wall), height, both=True), y=d / 4
    )
    s3d.cut(tool, rear, front, center)
    return s3d.cut(plate, tool)
