import math

import sand3d as s3d


def steering_bracket_alone():
    b0 = steering_bracket_body()
    return s3d.assembly("steering_bracket_alone", b0)


def steering_bracket_body():
    return s3d.group(
        "steering_bracket_body",
        s3d.transform(steering_bracket("steering_bracket"), x=0, y=0, z=24.5, rx=0, ry=0, rz=0),
    )


def steering_bracket(
    name,
    w=50,
    d=25,
    h=49,
    bore=3,
    saddle=19.57,
    neck=30,
    neck_offset=0.56,
    neck_h=15,
    saddle_z=17,
    arc_spacing=0.43,
    upper_pitch=22,
    lower_z=-14.5,
    foot_pitch=25,
    foot_offset=-11.94,
    foot_depth=10,
):
    top = h / 2
    bottom = -top
    shoulder = top - neck_h
    radius = saddle / 2
    angle = math.degrees(math.asin((top - saddle_z) / radius))
    reach = math.sqrt(radius**2 - (top - saddle_z) ** 2)
    left_c = neck_offset + arc_spacing / 2
    right_c = neck_offset - arc_spacing / 2
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (neck_offset + neck / 2, shoulder),
            (neck_offset + neck / 2, top),
            (right_c + reach, top),
            s3d.arc(center=(right_c, saddle_z), r=radius, start=angle, end=-angle),
            (left_c - reach, shoulder),
            s3d.arc(center=(left_c, saddle_z), r=radius, start=180 + angle, end=180 - angle),
            (neck_offset - neck / 2, top),
            (neck_offset - neck / 2, shoulder),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    cross_bores(body, bore, neck_offset, upper_pitch, top - bore, lower_z)
    foot_bores(body, bore, bottom, foot_offset + foot_pitch / 2, foot_pitch, foot_depth)
    return body


def cross_bores(body, diameter, x, pitch, upper_z, lower_z):
    frame = s3d.Frame((x, 0, upper_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=frame))
    s3d.hole(body, diameter, on=s3d.Frame((x, 0, lower_z), normal=(0, 1, 0)))


def foot_bores(body, diameter, z, x, pitch, depth):
    frame = s3d.Frame((x, 0, z), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=frame))
