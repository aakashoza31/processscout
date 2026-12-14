import math

import sand3d as s3d


def rotary_knob_alone():
    b0 = rotary_knob_body()
    return s3d.assembly("rotary_knob_alone", b0)


def rotary_knob_body():
    return s3d.group(
        "rotary_knob_body",
        s3d.transform(rotary_knob("rotary_knob"), x=0, y=0, z=7.51, rx=0, ry=0, rz=0),
    )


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
    body = s3d.pocket(
        body, s3d.polygon(6, flats / (3**0.5 / 2)), depth=depth, on=s3d.bbox(body, "-Z")
    )
    return body
