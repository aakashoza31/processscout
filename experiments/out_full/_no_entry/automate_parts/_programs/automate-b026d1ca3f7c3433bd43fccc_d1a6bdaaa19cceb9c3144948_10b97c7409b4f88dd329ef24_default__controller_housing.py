import math

import sand3d as s3d


def controller_housing_alone():
    b0 = controller_housing_body()
    return s3d.assembly("controller_housing_alone", b0)


def controller_housing_body():
    return s3d.group(
        "controller_housing_body",
        s3d.transform(controller_housing("controller_housing"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def controller_housing(name, x=20, y=80, z=40, wall=2.5, corner=10):
    housing = s3d.extrude(name, s3d.rect(z, y, r=corner), x, both=True)
    housing = s3d.shell(housing, wall)
    return s3d.at(housing, ry=90)
