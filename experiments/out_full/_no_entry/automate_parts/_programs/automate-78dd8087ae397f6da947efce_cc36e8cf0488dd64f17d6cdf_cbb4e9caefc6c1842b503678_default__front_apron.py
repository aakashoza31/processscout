import math

import sand3d as s3d


def front_apron_alone():
    b0 = front_apron_body()
    return s3d.assembly("front_apron_alone", b0)


def front_apron_body():
    return s3d.group(
        "front_apron_body",
        s3d.transform(front_apron("front_apron"), x=0, y=0, z=30.56, rx=0, ry=0, rz=0),
    )


def front_apron(name, width=19.05, length=609.6, height=61.12):
    half = length / 2
    top = [(-half, 0), (half, 0)]
    bottom = [
        (-half, -height),
        (-half * 0.65, -height * 0.66),
        (0, -height * 0.55),
        (half * 0.65, -height * 0.66),
        (half, -height),
    ]
    apron = s3d.body(name, [(-half, width), (half, width)], top, bottom)
    return s3d.at(apron, z=height / 2)
