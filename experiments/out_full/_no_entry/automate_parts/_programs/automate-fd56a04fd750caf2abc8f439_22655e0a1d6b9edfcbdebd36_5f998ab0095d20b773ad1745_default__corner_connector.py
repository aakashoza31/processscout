import math

import sand3d as s3d


def corner_connector_alone():
    b0 = corner_connector_body()
    return s3d.assembly("corner_connector_alone", b0)


def corner_connector_body():
    return s3d.group(
        "corner_connector_body",
        s3d.transform(corner_connector("corner_connector"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def corner_connector(name, w=42, bore_d=40, shaft_d=20, bore_depth=35):
    radius = shaft_d / 2
    outline = s3d.poly(
        [
            (-w / 2, -w / 2),
            (w / 2, -w / 2),
            (w / 2, w / 2),
            (-w / 2 + radius, w / 2),
            s3d.arc(center=(-w / 2 + radius, w / 2 - radius), r=radius, start=90, end=180),
            (-w / 2, -w / 2),
        ]
    )
    body = s3d.extrude(name, outline, w, both=True)
    connector_bores(body, bore_d, bore_depth, w)
    return body


def connector_bores(body, diameter, depth, width):
    inset = width - depth
    s3d.hole(body, diameter, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)), depth=depth)
    s3d.hole(body, diameter, on=s3d.Frame((0, -width / 2, 0), normal=(0, -1, 0)), depth=depth)
