import math

import sand3d as s3d


def angle_bracket_alone():
    b0 = angle_bracket_body()
    return s3d.assembly("angle_bracket_alone", b0)


def angle_bracket_body():
    return s3d.group(
        "angle_bracket_body",
        s3d.transform(angle_bracket("angle_bracket"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def angle_bracket(
    name,
    w=127,
    d=76.2,
    h=76.2,
    t=9.53,
    wall=6.35,
    end_r=4.8,
    bore=8.5,
    bore_x=8.73,
    hole_d=5.61,
    sink_d=10.44,
    pitch_r=31.75,
    sink_angle=82,
):
    x = w / 2
    z = h / 2
    upright = -x + wall
    floor = -z + t
    outline = s3d.poly(
        [
            (-x, -z),
            (x, -z),
            (x, floor - end_r),
            s3d.arc(center=(x - end_r, floor - end_r), r=end_r, start=0, end=90),
            (upright, floor),
            (upright, z - end_r),
            s3d.arc(center=(upright - end_r, z - end_r), r=end_r, start=0, end=90),
            (-x, z),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = base_bore(body, bore, bore_x, floor, t)
    body = mounting_holes(body, hole_d, sink_d, sink_angle, upright, wall, pitch_r)
    return body


def base_bore(body, diameter, x, z, depth):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, 0, z)))


def mounting_holes(body, diameter, sink, angle, x, wall, radius):
    face = s3d.Frame((x, 0, wall), normal=(1, 0, 0))
    return s3d.hole(
        body, diameter, depth=wall, csk=(sink, angle), on=s3d.ring(4, radius, start=45, on=face)
    )
