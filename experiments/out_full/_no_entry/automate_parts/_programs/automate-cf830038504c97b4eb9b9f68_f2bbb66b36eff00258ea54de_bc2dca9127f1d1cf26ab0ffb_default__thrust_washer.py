import math

import sand3d as s3d


def thrust_washer_alone():
    b0 = thrust_washer_body()
    return s3d.assembly("thrust_washer_alone", b0)


def thrust_washer_body():
    return s3d.group(
        "thrust_washer_body",
        s3d.transform(thrust_washer("thrust_washer"), x=0, y=0, z=0.75, rx=0, ry=0, rz=0),
    )


def thrust_washer(name, diameter=65.42, thickness=1.5):
    disk = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    return disk
