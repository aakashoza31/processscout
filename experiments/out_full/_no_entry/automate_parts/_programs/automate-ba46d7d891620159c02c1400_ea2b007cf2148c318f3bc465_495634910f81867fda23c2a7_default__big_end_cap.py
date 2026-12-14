import math

import sand3d as s3d


def big_end_cap_alone():
    b0 = big_end_cap_body()
    return s3d.assembly("big_end_cap_alone", b0)


def big_end_cap_body():
    return s3d.group(
        "big_end_cap_body",
        s3d.transform(big_end_cap("big_end_cap"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def big_end_cap(name, w=38.07, d=90, h=25, bore_d=50, rim_d=60, web=12, ear_length=18, hole_d=6):
    left = -w / 2
    shoulder = left + ear_length
    half_span = rim_d / 2
    bevel = web
    outline = s3d.poly(
        [
            (left, -(d - web) / 2),
            (shoulder, -(d - web) / 2),
            (shoulder, -half_span),
            (w / 2 - bevel, -half_span),
            (w / 2, -half_span + bevel),
            (w / 2, half_span - bevel),
            (w / 2 - bevel, half_span),
            (shoulder, half_span),
            (shoulder, (d - web) / 2),
            (left, (d - web) / 2),
        ]
    )
    body = s3d.extrude(name, outline, web, both=True)
    rib = s3d.at(s3d.extrude("bearing_rib", s3d.circle(rim_d), h, both=True), x=left)
    clip = s3d.at(
        s3d.extrude("half_space", s3d.rect(rim_d, rim_d), h, both=True), x=left + rim_d / 2
    )
    rib = s3d.intersect(rib, clip)
    body = s3d.join(body, rib)
    body = bearing_bore(body, left, bore_d)
    return drilled_ears(body, left, ear_length, d, web, hole_d)


def bearing_bore(body, axis_x, diameter):
    return s3d.hole(body, diameter, on=s3d.Frame((axis_x, 0, 0)))


def drilled_ears(body, left, length, span, diameter, hole_d):
    ear = s3d.at(
        s3d.extrude("ear", s3d.circle(diameter), length, both=True),
        x=left + length / 2,
        y=(span - diameter) / 2,
        ry=90,
    )
    body = s3d.join(body, ear, s3d.transform(s3d.copy(ear), mirror="y"))
    frames = s3d.grid(2, 1, span - diameter, on=s3d.Frame((left, 0, 0), normal=(-1, 0, 0)))
    return s3d.hole(body, hole_d, on=frames)
