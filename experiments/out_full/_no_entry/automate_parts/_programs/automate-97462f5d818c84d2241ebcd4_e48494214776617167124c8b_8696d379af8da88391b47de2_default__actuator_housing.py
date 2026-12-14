import math

import sand3d as s3d


def actuator_housing_alone():
    b0 = actuator_housing_body()
    return s3d.assembly("actuator_housing_alone", b0)


def actuator_housing_body():
    return s3d.group(
        "actuator_housing_body",
        s3d.transform(actuator_housing("actuator_housing"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def actuator_housing(name, w=50, d=50, h=70, bore=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(body, bore, depth=h)
    return body
