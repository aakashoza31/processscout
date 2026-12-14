import math

import sand3d as s3d


def octagonal_knob_alone():
    b0 = octagonal_knob_body()
    return s3d.assembly("octagonal_knob_alone", b0)


def octagonal_knob_body():
    return s3d.group(
        "octagonal_knob_body",
        s3d.transform(octagonal_knob("octagonal_knob"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def octagonal_knob(name, width=74.42, height=50.8):
    half = width / 2
    inset = width * (math.sqrt(2) - 1) / 2
    plan = s3d.poly(
        [
            (-inset, -half),
            (inset, -half),
            (half, -inset),
            (half, inset),
            (inset, half),
            (-inset, half),
            (-half, inset),
            (-half, -inset),
        ]
    )
    return s3d.extrude(name, plan, height, both=True)
