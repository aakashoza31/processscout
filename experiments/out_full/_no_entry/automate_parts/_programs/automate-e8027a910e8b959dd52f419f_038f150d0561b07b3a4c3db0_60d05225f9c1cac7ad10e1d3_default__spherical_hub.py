import math

import sand3d as s3d


def spherical_hub_alone():
    b0 = spherical_hub_body()
    return s3d.assembly("spherical_hub_alone", b0)


def spherical_hub_body():
    return s3d.group(
        "spherical_hub_body",
        s3d.transform(spherical_hub("spherical_hub"), x=0, y=0, z=4.16, rx=0, ry=0, rz=0),
    )


def spherical_hub(name, diameter=8.49, height=8.32):
    sphere = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2 - 0.08)
    plane = s3d.Frame((0, 0, -height / 2))
    return s3d.split(sphere, plane, keep="above")
