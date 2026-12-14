import math

import sand3d as s3d


def rod_end_block_alone():
    b0 = rod_end_block_body()
    return s3d.assembly("rod_end_block_alone", b0)


def rod_end_block_body():
    return s3d.group(
        "rod_end_block_body",
        s3d.transform(rod_end_block("rod_end_block"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def rod_end_block(
    name,
    width=12.5,
    length=26,
    thickness=10,
    bore_d=4.5,
    shaft_d=6.8,
    head_d=10,
    shaft_length=15,
    shaft_x=0.75,
):
    eye_y = length / 2 - head_d / 2
    shoulder_y = -length / 2 + shaft_length
    outline = s3d.poly(
        [
            (-thickness / 2, shoulder_y - eye_y),
            (thickness / 2, shoulder_y - eye_y),
            (head_d / 2, 0),
            s3d.arc(center=(0, 0), r=head_d / 2, start=0, end=180),
        ]
    )
    head = s3d.extrude(name, outline, width, both=True)
    cross_bore(head, bore_d)
    head = s3d.at(head, y=eye_y, ry=90)
    stem = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True),
        x=shaft_x,
        y=-length / 2 + shaft_length / 2,
        rx=90,
    )
    return s3d.join(head, stem)


def cross_bore(part, diameter):
    s3d.hole(part, diameter)
