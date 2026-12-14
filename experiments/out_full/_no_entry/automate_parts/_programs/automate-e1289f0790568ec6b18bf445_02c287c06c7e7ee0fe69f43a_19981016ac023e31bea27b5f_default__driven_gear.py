import math

import sand3d as s3d


def driven_gear_alone():
    b0 = driven_gear_body()
    return s3d.assembly("driven_gear_alone", b0)


def driven_gear_body():
    return s3d.group(
        "driven_gear_body",
        s3d.transform(driven_gear("driven_gear"), x=0, y=0, z=38.97, rx=0, ry=0, rz=0),
    )


def driven_gear(name, diameter=78, thickness=7, bore_d=6):
    teeth = 48
    module = diameter / (teeth + 2)
    gear = s3d.gear(name, teeth, module, thickness, bore=bore_d)
    gear = s3d.at(gear, rx=90, y=thickness / 2)
    face = s3d.Frame((0, thickness / 2, 0), normal=(0, 1, 0))
    positions = [
        (0, 21.99),
        (21.99, 0),
        (0, -21.99),
        (-21.99, 0),
        (15, 0),
        (-15, 0),
        (0, 15),
        (0, -15),
    ]
    frames = [face.move(x=x, z=z) for x, z in positions]
    s3d.hole(gear, bore_d, depth=5, on=frames)
    return gear
