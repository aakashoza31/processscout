import math

import sand3d as s3d


def wire_handle_alone():
    b0 = wire_handle_body()
    return s3d.assembly("wire_handle_alone", b0)


def wire_handle_body():
    return s3d.group(
        "wire_handle_body",
        s3d.transform(wire_handle("wire_handle"), x=0, y=0, z=13.82, rx=0, ry=0, rz=0),
    )


def wire_handle(name, w=58.42, d=3.81, h=27.45):
    return s3d.wire(name, handle_curve(w, h), d)


def handle_curve(w, h):
    # Surveyed centreline stations in the handle's XZ silhouette, scaled by its envelope.
    stations = [
        (w * -0.46, 0, h * -0.075),
        (w * -0.465, 0, h * 0.15),
        (w * -0.40, 0, h * 0.32),
        (w * -0.24, 0, h * 0.425),
        (0, 0, h * 0.32),
        (w * 0.14, 0, h * 0.02),
        (w * 0.24, 0, h * -0.105),
        (w * 0.34, 0, h * 0.04),
        (w * 0.40, 0, h * 0.03),
        (w * 0.46, 0, h * -0.17),
        (w * 0.46, 0, h * -0.34),
        (w * 0.34, 0, h * -0.42),
        (w * 0.225, 0, h * -0.44),
    ]
    return s3d.spline(stations)
