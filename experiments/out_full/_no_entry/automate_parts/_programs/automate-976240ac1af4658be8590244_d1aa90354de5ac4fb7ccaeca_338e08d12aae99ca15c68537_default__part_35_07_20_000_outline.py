import math

import sand3d as s3d


def part_35_07_20_000_outline_alone():
    b0 = part_35_07_20_000_outline_body()
    return s3d.assembly("part_35_07_20_000_outline_alone", b0)


def part_35_07_20_000_outline_body():
    return s3d.group(
        "part_35_07_20_000_outline_body",
        s3d.transform(
            part_35_07_20_000_outline("part_35_07_20_000_outline"),
            x=0,
            y=0,
            z=20.64,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_35_07_20_000_outline(
    name,
    length=28.79,
    body_d=41.28,
    rear_bore=34.92,
    bore_d=29.08,
    neck_d=32.31,
    lip_d=34.9,
    body_length=19.27,
    rear_depth=10.31,
    diaphragm_x=1.19,
    diaphragm_t=0.51,
    aperture=8.0,
):
    left = -length / 2
    shoulder = left + body_length
    rear_step = left + rear_depth
    nose_end = length / 2
    neck_start = shoulder + diaphragm_t
    neck_end = neck_start + 1.02
    lip_start = nose_end - diaphragm_t - 2.67
    # Axial section of the housing, from rear outer rim to front and back along its bore.
    outline = [
        (body_d / 2, left),
        (body_d / 2, shoulder),
        (neck_d / 2 + diaphragm_t, shoulder),
        (neck_d / 2, neck_start),
        (neck_d / 2, neck_end),
        (lip_d / 2, lip_start),
        (lip_d / 2, nose_end - diaphragm_t),
        (lip_d / 2 - diaphragm_t, nose_end),
        (32.41 / 2, nose_end),
        (bore_d / 2, 4.965),
        (bore_d / 2, 3.22),
        (23.8 / 2, 3.22),
        (23.8 / 2, diaphragm_x + diaphragm_t),
        (aperture / 2, diaphragm_x + diaphragm_t),
        (aperture / 2, diaphragm_x),
        (25.43 / 2, diaphragm_x),
        (25.43 / 2, 0.11),
        (bore_d / 2, 0.11),
        (bore_d / 2, rear_step),
        (rear_bore / 2, rear_step),
        (rear_bore / 2, left),
    ]
    housing = s3d.at(s3d.revolve(name, s3d.poly(outline)), ry=90)
    sleeve = inner_sleeve(rear_step, diaphragm_x, 22.86, 24.97)
    return s3d.join(housing, sleeve)


def inner_sleeve(start, end, inside, outside):
    profile = s3d.poly(
        [(inside / 2, start), (outside / 2, start), (outside / 2, end), (inside / 2, end)]
    )
    return s3d.at(s3d.revolve("inner_sleeve", profile), ry=90)
