import math

import sand3d as s3d


def clamp_carrier_alone():
    b0 = clamp_carrier_body()
    return s3d.assembly("clamp_carrier_alone", b0)


def clamp_carrier_body():
    return s3d.group(
        "clamp_carrier_body",
        s3d.transform(clamp_carrier("clamp_carrier"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def clamp_carrier(
    name,
    diameter=70.94,
    height=65,
    bore_d=8.1,
    pin_d=7.48,
    pin_x=0.87,
    pin_y=20.13,
    sides=21,
    pin_h=10,
    recess_depth=5,
    recess_d=12,
):
    radius = diameter / (2 * math.cos(90 / sides * math.pi / 180))
    center_x = -radius * (1 - math.cos(math.pi / sides)) / 2
    body = s3d.at(
        s3d.extrude(name, s3d.polygon(sides, 2 * radius), height - pin_h, both=True),
        x=center_x,
        z=-pin_h / 2,
    )
    bore(body, bore_d, recess_d, recess_depth, center_x)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_h), x=pin_x, y=pin_y, z=height / 2 - pin_h)
    return s3d.join(body, pin)


def bore(body, diameter, recess_d, recess_depth, center_x):
    s3d.hole(body, diameter, on=s3d.bbox(body, "+Z").move(x=center_x))
    s3d.hole(body, recess_d, depth=recess_depth, on=s3d.bbox(body, "-Z").move(x=center_x))
