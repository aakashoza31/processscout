import math

import sand3d as s3d


def upper_housing_alone():
    b0 = upper_housing_body()
    return s3d.assembly("upper_housing_alone", b0)


def upper_housing_body():
    return s3d.group(
        "upper_housing_body",
        s3d.transform(upper_housing("upper_housing"), x=0, y=0, z=333.43, rx=0, ry=0, rz=0),
    )


def upper_housing(name, w=1538.56, d=500, h=666.85):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    arch_tool = s3d.at(s3d.cylinder("arch_tool", 1000, d), rx=90, y=d / 2, z=-h / 2)
    body = s3d.cut(body, arch_tool)
    small_tool = s3d.at(s3d.cylinder("small_tool", 50, d), rx=90, x=700, y=d / 2, z=-h / 2)
    body = s3d.cut(body, small_tool)
    return body
