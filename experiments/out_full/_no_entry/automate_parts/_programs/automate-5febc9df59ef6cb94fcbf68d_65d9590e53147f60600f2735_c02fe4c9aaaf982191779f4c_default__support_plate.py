import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=37.54, rx=0, ry=0, rz=0),
    )


def support_plate(name, length=152.4, width=99.57, height=75.08, thickness=2):
    run = math.hypot(width, height)
    dy = thickness * height / (2 * run)
    dz = thickness * width / (2 * run)
    profile = s3d.poly(
        [
            (-width / 2 - dy, -height / 2 + dz),
            (width / 2 - dy, height / 2 + dz),
            (width / 2 + dy, height / 2 - dz),
            (-width / 2 + dy, -height / 2 - dz),
        ]
    )
    plate = s3d.extrude(name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    return plate
