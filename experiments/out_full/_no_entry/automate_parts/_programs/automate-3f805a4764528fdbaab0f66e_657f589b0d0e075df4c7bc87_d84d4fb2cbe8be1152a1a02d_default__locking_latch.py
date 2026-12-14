import math

import sand3d as s3d


def locking_latch_alone():
    b0 = locking_latch_body()
    return s3d.assembly("locking_latch_alone", b0)


def locking_latch_body():
    return s3d.group(
        "locking_latch_body",
        s3d.transform(locking_latch("locking_latch"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def locking_latch(name, w=16.77, d=22.18, h=30, bore_d=3, heel_r=2.245, nose_r=1.75, shoulder_r=2):
    outline = latch_outline(w, d, heel_r, nose_r, shoulder_r)
    latch = s3d.extrude(name, outline, h, both=True)
    latch = lower_relief(latch, h, shoulder_r)
    return drill_pivot(latch, bore_d)


def latch_outline(w, d, heel_r, nose_r, shoulder_r):
    # The plan consists of the heel, two shoulder quadrants, the concave
    # neck, round tip, and the tangent outer pair of circular faces.
    heel = (-6.14, -8.61)
    shoulder = (0.89, -8.85)
    upper = (shoulder[0], -5.01)
    neck = (11.53, -5.82)
    tip = (6.63, 9.34)
    outer = (0.21, -7.01)
    back = (-11.2, 8.49)
    outer_r = outer[0] + w / 2
    dx = back[0] - outer[0]
    dy = back[1] - outer[1]
    tangent = math.degrees(math.atan2(dy, dx))
    back_r = math.hypot(dx, dy) - outer_r
    neck_r = 26.84 / 2
    neck_end = 125.5
    neck_start = math.degrees(math.acos((upper[1] + shoulder_r - neck[1]) / neck_r))
    neck_start = 90 + math.degrees(math.acos((upper[1] + shoulder_r - neck[1]) / neck_r))
    return s3d.poly(
        [
            (outer[0] - outer_r, outer[1]),
            s3d.arc(center=heel, r=heel_r, start=180, end=270),
            s3d.arc(center=shoulder, r=shoulder_r, start=270, end=360),
            s3d.arc(center=upper, r=shoulder_r, start=0, end=90),
            s3d.arc(center=neck, r=neck_r, start=neck_start, end=neck_end),
            s3d.arc(center=tip, r=nose_r, start=neck_end - 180, end=136.6),
            s3d.arc(center=back, r=back_r, start=-43.4, end=tangent - 180),
            s3d.arc(center=outer, r=outer_r, start=tangent, end=180),
        ]
    )


def lower_relief(ob, h, r):
    # Lower heel is relieved to a smooth bowed edge, tangent to the two flats.
    profile = s3d.poly(
        [
            (-1.6, -10.855),
            s3d.spline(
                [
                    (-1.6, -10.855),
                    (0.8, -10.55),
                    (1.55, -8.5),
                    (1.6, -6.9),
                    (1.3, -4.7),
                    (0.8, -3.4),
                    (-1.6, -3.01),
                ],
                tangents=((1, 0), (-1, 0)),
            ),
            (4, -3.01),
            (4, -10.855),
        ]
    )
    tool = s3d.at(s3d.extrude("lower relief", profile, h / 2), z=-h / 2)
    return s3d.cut(ob, tool)


def drill_pivot(ob, d):
    return s3d.hole(ob, d, on=(-4.89, -7.01))
