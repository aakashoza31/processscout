import math

import sand3d as s3d


def sprocket_alone():
    b0 = sprocket_body()
    return s3d.assembly("sprocket_alone", b0)


def sprocket_body():
    return s3d.group(
        "sprocket_body",
        s3d.transform(sprocket("sprocket"), x=0, y=0, z=107.03, rx=0, ry=0, rz=0),
    )


def sprocket(name, diameter=218.88, thickness=25.4):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, 38.17, on=(-109.32, -0.39))
    s3d.hole(plate, 38.35, on=(57.13, 93.03))
    s3d.hole(plate, 39.76, on=(-57.76, 92.49))
    s3d.hole(plate, 40.36, on=(-97.97, -48.92))
    s3d.hole(plate, 40.52, on=(98.21, 48.14))
    s3d.hole(plate, 40.73, on=(98.21, -48.92))
    s3d.hole(plate, 40.79, on=(109.56, -0.39))
    s3d.hole(plate, 41.12, on=(-97.97, 48.14))
    s3d.hole(plate, 42.1, on=(0.12, 109.05))
    s3d.hole(plate, 42.75, on=(-60.88, -91.26))
    s3d.hole(plate, 43.21, on=(60.88, -91.41))
    s3d.hole(plate, 49.55, on=(0.12, -109.83))
    return s3d.at(plate, rx=90)
