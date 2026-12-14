import math

import sand3d as s3d


def right_handle_scale_alone():
    b0 = right_handle_scale_body()
    return s3d.assembly("right_handle_scale_alone", b0)


def right_handle_scale_body():
    return s3d.group(
        "right_handle_scale_body",
        s3d.transform(
            right_handle_scale("right_handle_scale"), x=0, y=0, z=23.98, rx=0, ry=0, rz=0
        ),
    )


def right_handle_scale(
    name,
    length=147.91,
    thickness=3.81,
    height=47.95,
    ring_d=34.34,
    eye_d=27.94,
    pin_d=6.35,
    edge_r=1.27,
):
    # Stations measured along the back and the finger scallop in the side elevation.
    back = [
        (-70.4, -8.2),
        (-70.8, -2),
        (-67.8, 9),
        (-61.5, 19),
        (-55.9, height / 2),
        (-40, 23.7),
        (-15, 20.8),
        (15, 16.2),
        (40, 12.5),
        (55.37, 11.78),
    ]
    scallop = [
        (39.23, -11.26),
        (24, -7.4),
        (5, -8),
        (-15, -10.3),
        (-30, -10.9),
        (-43, -7.6),
        (-54, -1.9),
        (-62, -1.8),
        (-68, -4),
        (-70.4, -8.2),
    ]
    outline = s3d.poly(
        [
            s3d.spline(back),
            s3d.arc(center=(55.37, -5.39), r=ring_d / 2, start=90, end=-160),
            s3d.spline(scallop),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = round_scale(plate, edge_r)
    plate = drill_scale(plate, eye_d, pin_d)
    return s3d.at(plate, rx=90, y=-0.263)


def round_scale(plate, radius):
    return s3d.fillet(plate, radius, edges="top")


def drill_scale(plate, eye_d, pin_d):
    s3d.hole(plate, eye_d, on=(55.37, -5.39))
    return s3d.hole(plate, pin_d, on=(-55.88, 7.04), csk=(pin_d + 2 * 1.27, 90))
