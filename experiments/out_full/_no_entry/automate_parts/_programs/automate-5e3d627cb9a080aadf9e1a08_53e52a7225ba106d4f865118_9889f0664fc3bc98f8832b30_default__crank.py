import math

import sand3d as s3d


def crank_alone():
    b0 = crank_body()
    return s3d.assembly("crank_alone", b0)


def crank_body():
    return s3d.group(
        "crank_body",
        s3d.transform(crank("crank"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def crank(name, length=184.15, depth=38.1, thickness=31.75, pin_d=19.05):
    web_depth = depth / 2
    pitch = (length - thickness) / 2
    web = s3d.extrude(name, s3d.slot(length, thickness), web_depth, both=True)
    web = s3d.at(web, rx=90, y=web_depth / 2)
    web = end_bore(web, pin_d, pitch)
    pins = rear_pins(pin_d, web_depth, pitch)
    return s3d.join(web, pins)


def end_bore(part, diameter, offset):
    return s3d.hole(part, diameter, on=s3d.bbox(part, "+Y").move(x=offset))


def rear_pins(diameter, length, pitch):
    pin = s3d.extrude("pin", s3d.circle(diameter), length, both=True)
    frames = s3d.grid(2, 1, pitch)
    pins = s3d.at(pin, on=frames, rx=90, y=-length / 2)
    return s3d.transform(pins, x=pitch / 2)
