import math

import sand3d as s3d


def bearing_bracket_alone():
    b0 = bearing_bracket_body()
    return s3d.assembly("bearing_bracket_alone", b0)


def bearing_bracket_body():
    return s3d.group(
        "bearing_bracket_body",
        s3d.transform(bearing_bracket("bearing_bracket"), x=0, y=0, z=26, rx=0, ry=0, rz=0),
    )


def bearing_bracket(
    name,
    w=42.5,
    d=31,
    h=52,
    bore_d=25,
    wall=3,
    cap=2,
    bore_x=-3.75,
    shoulder=6.81,
    nose_half=3.5,
    window_top=18.5,
    window_knee=9.5,
    window_back=1.71,
    hole_d=6,
    hole_x=16.81,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (shoulder, -h / 2),
            (w / 2, -nose_half),
            (w / 2, nose_half),
            (shoulder, h / 2),
            (-w / 2, h / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = bearing_opening(body, w, d, h, bore_d, bore_x, wall, cap)
    body = side_windows(body, d, wall, window_back, shoulder, bore_d / 2, window_top, window_knee)
    s3d.hole(body, hole_d, on=s3d.Frame((hole_x, -d / 2, 0), normal=(0, -1, 0)))
    return body


def bearing_opening(body, w, d, h, diameter, x, wall, cap):
    s3d.hole(body, diameter, on=s3d.Frame((x, 0, h / 2 - cap)), depth=h - 2 * cap)
    length = w / 2 - x
    tool = s3d.at(
        s3d.extrude("opening", s3d.rect(length, d - 2 * wall), h - 2 * cap, both=True),
        x=x + length / 2,
    )
    return s3d.cut(body, tool)


def side_windows(body, d, wall, back, shoulder, front, top, knee):
    profile = s3d.poly(
        [
            (back, -top),
            (shoulder, -top),
            (front, -knee),
            (front, knee),
            (shoulder, top),
            (back, top),
        ]
    )
    tool = s3d.at(s3d.extrude("window", profile, d, both=True), rx=90)
    return s3d.cut(body, tool)
