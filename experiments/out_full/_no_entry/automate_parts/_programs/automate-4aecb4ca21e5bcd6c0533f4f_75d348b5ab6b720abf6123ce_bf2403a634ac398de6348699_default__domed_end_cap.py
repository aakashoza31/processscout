import math

import sand3d as s3d


def domed_end_cap_alone():
    b0 = domed_end_cap_body()
    return s3d.assembly("domed_end_cap_alone", b0)


def domed_end_cap_body():
    return s3d.group(
        "domed_end_cap_body",
        s3d.transform(domed_end_cap("domed_end_cap"), x=0, y=0, z=57.28, rx=0, ry=0, rz=0),
    )


def domed_end_cap(
    name,
    length=92.15,
    diameter=114.56,
    tube_d=78.74,
    bore_d=73.66,
    mouth_d=46.1,
    flange_x=12.08,
    flange_t=3.23,
    outer_length=80.32,
    inner_length=82.03,
    lip_length=3.3,
):
    end = length / 2
    root = -end
    shoulder = root + outer_length
    bore_end = root + inner_length
    r = diameter / 2
    wall = (tube_d - bore_d) / 2
    profile = s3d.poly(
        [
            (tube_d / 2, root),
            (tube_d / 2, shoulder),
            s3d.spline([(tube_d / 2, shoulder), (r - wall, flange_x)]),
            (r - wall, flange_x),
            (r, flange_x),
            (r, flange_x + flange_t),
            s3d.spline(
                [
                    (r, flange_x + flange_t),
                    (r - wall * 2, 24),
                    (48.26, 30.95),
                    (39, 39),
                    (mouth_d / 2 + wall * 2, end),
                ]
            ),
            (mouth_d / 2, end),
            (mouth_d / 2, end - lip_length),
            (bore_d / 2, bore_end),
            (bore_d / 2, root),
        ]
    )
    cap = s3d.revolve(name, profile)
    return s3d.at(cap, ry=90)
