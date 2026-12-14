import math

import sand3d as s3d


def barrel_alone():
    b0 = barrel_body()
    return s3d.assembly("barrel_alone", b0)


def barrel_body():
    return s3d.group(
        "barrel_body",
        s3d.transform(barrel("barrel"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def barrel(
    name,
    length=110,
    height=19.7,
    shaft_d=12.3,
    bore_d=8.3,
    axis_y=5.78,
    head_length=15,
    wall=2,
    back_y=-21.67,
    sleeve_d=13.7,
    sleeve_length=16.32,
):
    tube = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), length - wall, both=True),
        ry=90,
        x=-wall / 2,
        y=axis_y,
    )
    head_width = axis_y - back_y
    head = s3d.at(
        s3d.extrude("head", s3d.rect(head_length, head_width), height, both=True),
        x=(length - head_length) / 2,
        y=(axis_y + back_y) / 2,
    )
    channel(head, length, head_length, head_width, height, wall, axis_y, back_y)
    sleeve = s3d.at(
        s3d.extrude("sleeve", s3d.circle(sleeve_d), sleeve_length, both=True),
        ry=90,
        x=(length - sleeve_length) / 2,
        y=axis_y,
    )
    s3d.join(tube, head, sleeve)
    s3d.hole(tube, bore_d, on=s3d.Frame((length / 2, axis_y, 0), normal=(1, 0, 0)))
    return tube


def channel(ob, length, head_length, width, height, wall, axis_y, back_y):
    cavity = s3d.at(
        s3d.extrude(
            "channel", s3d.rect(head_length, width - wall * 2.5), height - wall * 2, both=True
        ),
        x=(length - head_length) / 2 - wall,
        y=(axis_y + back_y + wall * 2.5) / 2,
    )
    s3d.cut(ob, cavity)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(head_length + wall, wall * 2), height / 2, both=True),
        x=(length - head_length) / 2,
        y=back_y + wall / 2,
    )
    s3d.cut(ob, notch)
