import math

import sand3d as s3d


def swivel_hub_alone():
    b0 = swivel_hub_body()
    return s3d.assembly("swivel_hub_alone", b0)


def swivel_hub_body():
    return s3d.group(
        "swivel_hub_body",
        s3d.transform(swivel_hub("swivel_hub"), x=0, y=0, z=12.71, rx=0, ry=0, rz=0),
    )


def swivel_hub(
    name,
    body_d=14.29,
    height=25.4,
    shaft_d=11.43,
    shaft_l=3.41,
    pin_d=6.35,
    pin_l=6.35,
    bore_d=12.19,
    bore_depth=22.86,
    pitch=22.56,
    rim_r=1.27,
    bevel=0.635,
):
    hub = s3d.at(s3d.cylinder(name, body_d, height), z=-height / 2)
    s3d.fillet(hub, rim_r, edges="top")
    s3d.chamfer(hub, bevel, edges="bottom")
    add_trunnions(hub, shaft_d, shaft_l, pin_d, pin_l, pitch)
    blind_bore(hub, bore_d, bore_depth)
    return hub


def add_trunnions(hub, shaft_d, shaft_l, pin_d, pin_l, pitch):
    shoulder = (pitch - pin_l) / 2
    boss = s3d.at(s3d.cylinder("boss", shaft_d, shaft_l), ry=90, x=shoulder - shaft_l)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_l), ry=90, x=shoulder)
    half = s3d.join(boss, pin)
    other = s3d.transform(s3d.copy(half), mirror="x")
    s3d.join(hub, half, other)


def blind_bore(hub, diameter, depth):
    s3d.hole(hub, diameter, depth=depth, on=s3d.bbox(hub, "-Z"))
