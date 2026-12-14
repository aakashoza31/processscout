import math
import sand3d as s3d


def telescoping_knob():
    lower_knob = lower_knob_body()
    sliding_sleeve = sleeve(lower_knob, "sliding_sleeve", x=-3.19, y=0.03, z=29.35, rx=-180, ry=27.2)
    upper_knob = knob(sliding_sleeve, "upper_knob", z=-13.93)
    return s3d.assembly("telescoping_knob", lower_knob, sliding_sleeve, upper_knob)


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(-24.7, 0))
    s3d.joint(f"{name}_spin", sliding_sleeve, frame, kind="continuous")
    return sliding_sleeve


def knob(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_knob = s3d.at(upper_knob_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", upper_knob, frame, kind="prismatic", range=(0, 41.9))
    s3d.joint(f"{name}_spin", upper_knob, frame, kind="continuous")
    return upper_knob


def lower_knob_body():
    rotary_knob_1 = rotary_knob("rotary_knob_1")
    rotary_knob_1 = s3d.transform(rotary_knob_1, x=-5.77, y=0.03, z=24.32, ry=27.2)
    return s3d.group("lower_knob", rotary_knob_1)


def sliding_sleeve_body(name):
    sliding_sleeve_piece = spacer_sleeve(f"{name}_piece")
    sliding_sleeve_piece = s3d.transform(sliding_sleeve_piece, z=26.33)
    return s3d.group(name, sliding_sleeve_piece)


def upper_knob_body(name):
    upper_knob_piece = rotary_knob(f"{name}_piece")
    upper_knob_piece = s3d.transform(upper_knob_piece, z=-5.65)
    return s3d.group(name, upper_knob_piece)


def rotary_knob(
    name,
    d=56.57,
    h=15.02,
    bore_d=23.25,
    shaft_d=7.5,
    fillet_r=5.08,
    recess_depth=3.5,
    socket_flat=9.66,
    socket_depth=5.42,
    hole_d=5.11,
    shoulder_d=46.41,
):
    r = d / 2
    top = h - 0.12
    floor = top - recess_depth
    shoulder = shoulder_d / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, 0),
                (shoulder, 0),
                s3d.arc(center=(shoulder, fillet_r), r=fillet_r, start=-90, end=0),
                s3d.spline(
                    [(r, fillet_r), (r - 1, 8), (r - 5, 12), (bore_d / 2 + 3, top)],
                    tangents=((-1, 1), (-1, 0)),
                ),
                (bore_d / 2, top),
                (bore_d / 2, floor),
                (shaft_d / 2, floor),
                (shaft_d / 2, top),
                (0, top),
            ]
        ),
    )
    body = spindle_bore(body, hole_d, socket_flat, socket_depth)
    return s3d.transform(body, z=-h / 2)


def spindle_bore(body, diameter, flats, depth):
    body = s3d.hole(body, diameter)
    body = s3d.pocket(body, s3d.polygon(6, flats / (3**0.5 / 2)), depth=depth, on=s3d.bbox(body, "-Z"))
    return body


def spacer_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(12.26), 7.0, both=True)
    s3d.hole(ob, 8.26)
    return s3d.at(ob)
