import math

import sand3d as s3d


def hex_spacer_alone():
    b0 = hex_spacer_body()
    return s3d.assembly("hex_spacer_alone", b0)


def hex_spacer_body():
    return s3d.group(
        "hex_spacer_body",
        s3d.transform(hex_spacer("hex_spacer"), x=0, y=0, z=0.8, rx=0, ry=0, rz=0),
    )


def hex_spacer(name, across_corners=16.5, thickness=1.587):
    body = s3d.extrude(name, s3d.polygon(6, across_corners), thickness)
    return s3d.at(body, z=-thickness / 2)
