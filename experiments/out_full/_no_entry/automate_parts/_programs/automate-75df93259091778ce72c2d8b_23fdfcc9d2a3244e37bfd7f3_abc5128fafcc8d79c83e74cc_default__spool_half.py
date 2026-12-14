import math

import sand3d as s3d


def spool_half_alone():
    b0 = spool_half_body()
    return s3d.assembly("spool_half_alone", b0)


def spool_half_body():
    return s3d.group(
        "spool_half_body",
        s3d.transform(spool_half("spool_half"), x=0, y=0, z=16.33, rx=0, ry=0, rz=0),
    )


def spool_half(
    name,
    length=18.76,
    diameter=32.66,
    small_shaft=16.14,
    bore=5.4,
    inner_d=14.96,
    mouth_d=24.91,
    flange_d=29.4,
    stem_length=6.3,
    flange_length=4.8,
    left_wall=0.8,
    right_wall=1.24,
    cavity_length=10.55,
    mouth_length=4.1,
):
    left = -length / 2
    right = length / 2
    shoulder = right - right_wall - flange_length
    stem_end = left + stem_length
    cone_start = left + left_wall + cavity_length
    cone_end = right - right_wall - mouth_length
    outline = s3d.poly(
        [
            (bore / 2, left),
            (small_shaft / 2, left),
            (small_shaft / 2, stem_end),
            shoulder_curve(small_shaft / 2, flange_d / 2, stem_end, shoulder, left_wall),
            (flange_d / 2, right - right_wall),
            s3d.spline(
                [(flange_d / 2, right - right_wall), (diameter / 2, right)],
                tangents=((1, 1), (1, 1)),
            ),
            (bore / 2, right),
            (bore / 2, right - right_wall),
            (mouth_d / 2, right - right_wall),
            (mouth_d / 2, cone_end),
            (inner_d / 2, cone_start),
            (inner_d / 2, left + left_wall),
            (bore / 2, left + left_wall),
        ]
    )
    result = s3d.revolve(name, outline)
    return s3d.at(result, ry=90)


def shoulder_curve(stem_r, flange_r, start, end, wall):
    return s3d.spline(
        [
            (stem_r, start),
            (stem_r + wall / 2, 0),
            (stem_r + wall * 1.5, end / 2),
            (flange_r - wall * 3, end - wall),
            (flange_r, end),
        ],
        tangents=((0, 1), (1, 2)),
    )
