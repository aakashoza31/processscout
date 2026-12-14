import math

import sand3d as s3d


def lower_cable_bracket_alone():
    b0 = lower_cable_bracket_body()
    return s3d.assembly("lower_cable_bracket_alone", b0)


def lower_cable_bracket_body():
    return s3d.group(
        "lower_cable_bracket_body",
        s3d.transform(lower_cable_bracket("lower_cable_bracket"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def lower_cable_bracket(name, w=56.43, d=27.5, h=40, t=5, bore_d=5.5, slot_pitch=30, lean=15):
    right = w / 2
    web_y = d / 2 - t * 2
    cap_x = -right + t / 2
    cap_y = d / 2 - t / 2
    a = math.radians(lean)
    nx, ny = math.cos(a), math.sin(a)
    inner_x = cap_x + t / 2 * nx
    inner_y = cap_y + t / 2 * ny
    elbow_x = inner_x + (inner_y - web_y - t / 2) * math.tan(a)
    outer_x = cap_x - t / 2 * nx
    outer_y = cap_y - t / 2 * ny
    heel_x = outer_x + (outer_y - web_y + t / 2) * math.tan(a)
    outline = s3d.poly(
        [
            (heel_x, web_y - t / 2),
            (right - t, web_y - t / 2),
            (right - t, -d / 2),
            (right, -d / 2),
            (right, web_y + t / 2),
            (elbow_x, web_y + t / 2),
            (inner_x, inner_y),
            s3d.arc(center=(cap_x, cap_y), r=t / 2, start=lean, end=180 + lean),
            (heel_x, web_y - t / 2),
        ]
    )
    bracket = s3d.extrude(name, outline, h, both=True)
    bracket = bottom_flange(bracket, right, d, h, t, heel_x, web_y, lean)
    bracket = mounting_holes(bracket, right, d, h, t, bore_d)
    slot_x = right - t * 2 - slot_pitch / 2
    frame = s3d.Frame((slot_x, web_y + t / 2, 0), (0, 1, 0), (0, 0, 1))
    return s3d.pocket(bracket, s3d.slot(slot_pitch + bore_d, bore_d), depth=t, on=frame)


def bottom_flange(ob, right, d, h, t, heel_x, web_y, lean):
    low_x = heel_x + (web_y - t / 2 + d / 2) * math.tan(math.radians(lean))
    flange = s3d.at(
        s3d.extrude(
            "bottom_flange",
            s3d.poly(
                [(heel_x, web_y - t / 2), (right, web_y - t / 2), (right, -d / 2), (low_x, -d / 2)]
            ),
            t,
        ),
        z=-h / 2,
    )
    ob = s3d.join(ob, flange)
    opening = s3d.poly(
        [
            (heel_x + t, web_y - t / 2),
            (right - t, web_y - t / 2),
            (right - t, -d / 2 + t),
            (low_x + t, -d / 2 + t),
        ],
        fillet=t / 2,
    )
    return s3d.pocket(ob, opening, depth=t, on=s3d.Frame((0, 0, -h / 2 + t)))


def mounting_holes(ob, right, d, h, t, diameter):
    frame = s3d.Frame((right, -d / 2 + t * 2, 0), (1, 0, 0), (0, 0, 1))
    return s3d.hole(ob, diameter, depth=t, on=s3d.grid(1, 2, 0, h / 2, on=frame))
