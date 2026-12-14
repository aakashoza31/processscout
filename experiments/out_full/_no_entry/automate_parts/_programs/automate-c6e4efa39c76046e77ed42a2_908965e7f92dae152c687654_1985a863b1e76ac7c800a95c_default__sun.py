import math

import sand3d as s3d


def sun_alone():
    b0 = sun_body()
    return s3d.assembly("sun_alone", b0)


def sun_body():
    return s3d.group(
        "sun_body",
        s3d.transform(sun("sun"), x=0, y=0, z=14.28, rx=0, ry=0, rz=0),
    )


def sun(name, width=5, module=2.03, bore=8, key_width=2, key_top=5, teeth=12):
    body = s3d.gear(name, teeth, module, width, bore=bore)
    body = keyway(body, key_width, key_top, width)
    body = s3d.transform(body, rz=180 / teeth)
    return s3d.transform(body, y=width / 2, rx=90)


def keyway(body, width, top, depth):
    return s3d.pocket(body, s3d.rect(width, top), depth=depth, on=s3d.Frame((0, top / 2, depth)))
