import math

import sand3d as s3d


def back_side_bracket_alone():
    b0 = back_side_bracket_body()
    return s3d.assembly("back_side_bracket_alone", b0)


def back_side_bracket_body():
    return s3d.group(
        "back_side_bracket_body",
        s3d.transform(back_side_bracket("back_side_bracket"), x=0, y=0, z=247.03, rx=0, ry=0, rz=0),
    )


def back_side_bracket(
    name,
    w=142.47,
    t=5,
    h=494.05,
    crown_r=65,
    heel_r=35,
    opening_r=20,
    rail_x=29.15,
    foot_x=26.76,
    crown_x=36.76,
    heel_z=-103.19,
):
    top = h / 2
    heel_x = -w / 2 + heel_r
    angle = 10
    sine = math.sin(math.radians(angle))
    cosine = math.cos(math.radians(angle))
    outline = s3d.poly(
        [
            (w / 2, top),
            (crown_x, top),
            s3d.arc(center=(crown_x, top - crown_r), r=crown_r, start=90, end=180 - angle),
            (heel_x - heel_r * cosine, heel_z + heel_r * sine),
            s3d.arc(center=(heel_x, heel_z), r=heel_r, start=180 - angle, end=270 - 30),
            (foot_x, -180),
            (foot_x, -top),
            (w / 2, -top + t + 3),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = cut_windows(plate, rail_x, opening_r, sine, cosine)
    plate = mounting_holes(plate, crown_x, top, heel_x, heel_z, foot_x, t)
    return s3d.at(plate, rx=90)


def cut_windows(plate, rail_x, r, sine, cosine):
    bottom = -16.47
    left = -7.1
    summit = 200
    cap = r / 2
    start = (rail_x - cap - cap * sine, summit + cap * cosine)
    upper = s3d.poly(
        [
            (rail_x, summit),
            s3d.arc(center=(rail_x - cap, summit), r=cap, start=0, end=100),
            s3d.spline(
                [start, (cap / 2, summit + cap / 2), (-1, summit - r / 2 - 3)],
                tangents=((-1, 0), (0, -1)),
            ),
            (left - r * cosine, bottom + r * sine),
            s3d.arc(center=(left, bottom), r=r, start=170, end=270),
            (rail_x - r, bottom - r),
            s3d.arc(center=(rail_x - r, bottom), r=r, start=270, end=360),
        ]
    )
    shoulder = -82
    inner_left = -17
    toe = -160
    lower = s3d.poly(
        [
            (rail_x, shoulder),
            s3d.arc(center=(rail_x - r, shoulder), r=r, start=0, end=90),
            (inner_left, shoulder + r),
            s3d.arc(center=(inner_left, shoulder), r=r, start=90, end=170),
            (inner_left - r - r / 4, shoulder - r - 15),
            (rail_x - cap - cap / 2, toe - cap * math.sqrt(3) / 2),
            s3d.arc(center=(rail_x - cap, toe), r=cap, start=240, end=360),
        ]
    )
    return s3d.pocket(s3d.pocket(plate, upper), lower)


def mounting_holes(plate, crown_x, top, heel_x, heel_z, foot_x, t):
    small = 3
    plate = s3d.hole(plate, small, on=s3d.along([(-13, 189, 0), (-45, -42, 0)], count=4))
    plate = s3d.hole(plate, small, on=(crown_x, top - 15))
    plate = s3d.hole(plate, small, on=(heel_x - 20, heel_z - t * 2))
    plate = s3d.hole(plate, small, on=(heel_x - t * 2, heel_z - 30))
    plate = s3d.hole(plate, small, on=(foot_x + t * 2, -180))
    return s3d.hole(plate, t * 2, on=s3d.grid(1, 2, 0, 90, on=s3d.Frame((foot_x + 20, -113, 0))))
