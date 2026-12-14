import math

import sand3d as s3d


def ram_sleeve_alone():
    b0 = ram_sleeve_body()
    return s3d.assembly("ram_sleeve_alone", b0)


def ram_sleeve_body():
    return s3d.group(
        "ram_sleeve_body",
        s3d.transform(ram_sleeve("ram_sleeve"), x=0, y=0, z=53.5, rx=0, ry=0, rz=0),
    )


def ram_sleeve(name, diameter=87.5, length=106):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    return s3d.at(body, z=0.5)
