import math

import sand3d as s3d


def curved_link_alone():
    b0 = curved_link_body()
    return s3d.assembly("curved_link_alone", b0)


def curved_link_body():
    return s3d.group(
        "curved_link_body",
        s3d.transform(curved_link("curved_link"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def curved_link(name, length=101.6, thickness=2.54, width=25.4):
    radius = width / 2
    x_spacing = length - width
    center_spacing = math.hypot(x_spacing, width)
    angle = math.degrees(math.atan2(width, x_spacing))
    profile = s3d.slot(center_spacing + width, width)
    part = s3d.extrude(name, profile, thickness, both=True)
    part = s3d.at(part, rx=90)
    part = s3d.at(part, ry=angle)
    return part
