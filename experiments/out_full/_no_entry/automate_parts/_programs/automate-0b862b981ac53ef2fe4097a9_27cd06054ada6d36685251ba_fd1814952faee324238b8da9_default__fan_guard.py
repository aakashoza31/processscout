import math

import sand3d as s3d


def fan_guard_alone():
    b0 = fan_guard_body()
    return s3d.assembly("fan_guard_alone", b0)


def fan_guard_body():
    return s3d.group(
        "fan_guard_body",
        s3d.transform(fan_guard("fan_guard"), x=0, y=0, z=15.54, rx=0, ry=0, rz=0),
    )


def fan_guard(
    name,
    width=122.7,
    diameter=139.4,
    height=30.3,
    axis_x=6.86,
    hub_bore=24.24,
    counterbore=37.37,
    window_outer=85,
    window_inner=47.59,
    bolt_pitch=62,
    vent_length=18,
    vent_width=6,
    groove_depth=4,
):
    radius = diameter / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), height, both=True), x=axis_x)
    limit = s3d.at(
        s3d.extrude("flat", s3d.rect(width, diameter), height + 2, both=True),
        x=axis_x - radius + width / 2,
    )
    s3d.intersect(body, limit)
    annular_windows(body, axis_x, window_inner / 2, window_outer / 2, height, 5)
    vent_ring(body, axis_x, diameter, vent_length, vent_width, height)
    s3d.hole(body, hub_bore, on=body.face("top").move(x=axis_x), cbore=(counterbore, 8.09))
    s3d.hole(
        body,
        5,
        on=s3d.ring(3, bolt_pitch / 2, start=60, on=s3d.Frame((axis_x, 0, height / 2))),
        depth=height - 5,
        csk=(13.71, 90),
    )
    rim_groove(body, axis_x, radius, groove_depth, height)
    s3d.fillet(body, 1, edges="top")
    return body


def annular_windows(body, cx, ri, ro, height, floor):
    angle = 80
    profile = s3d.poly(
        [
            (ri, 0),
            (ro, 0),
            s3d.arc(center=(0, 0), r=ro, start=0, end=angle),
            (ri * math.cos(math.radians(angle)), ri * math.sin(math.radians(angle))),
            s3d.arc(center=(0, 0), r=ri, start=angle, end=0),
        ],
        fillet=2,
    )
    tool = s3d.extrude("window", profile, height - floor)
    s3d.cut(
        body,
        s3d.at(
            tool, on=s3d.ring(3, 0, start=-angle / 2, on=s3d.Frame((cx, 0, -height / 2 + floor)))
        ),
    )


def vent_ring(body, cx, diameter, length, width, height):
    count = 18
    phase = 180 / count
    pitch_radius = diameter * 0.405
    tilt = math.degrees(math.atan(2 * pitch_radius * math.tan(math.radians(phase)) / height))
    tool = s3d.extrude("vent", s3d.slot(length, width), height * 2, both=True)
    tool = s3d.at(tool, rx=tilt)
    s3d.cut(
        body, s3d.at(tool, on=s3d.ring(count, pitch_radius, start=phase, on=s3d.Frame((cx, 0, 0))))
    )


def rim_groove(body, cx, radius, depth, height):
    tool = s3d.revolve(
        "rim_groove",
        s3d.poly(
            [
                (radius + 1, -height / 2 + 5),
                (radius - depth, -height / 2 + 8),
                (radius - depth, -height / 2 + 10),
                (radius + 1, -height / 2 + 12),
            ],
            fillet=1,
        ),
    )
    s3d.cut(body, s3d.at(tool, x=cx))
