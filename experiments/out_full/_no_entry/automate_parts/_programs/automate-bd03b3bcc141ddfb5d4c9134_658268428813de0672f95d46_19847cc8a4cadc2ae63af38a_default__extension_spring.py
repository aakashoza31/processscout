import math

import sand3d as s3d


def extension_spring_alone():
    b0 = extension_spring_body()
    return s3d.assembly("extension_spring_alone", b0)


def extension_spring_body():
    return s3d.group(
        "extension_spring_body",
        s3d.transform(extension_spring("extension_spring"), x=0, y=0, z=1.61, rx=0, ry=0, rz=0),
    )


def extension_spring(name, length=92.11, diameter=3.1, pitch=1.08, wire_d=0.094):
    path = s3d.helix(diameter - wire_d, pitch, length)
    spring = s3d.wire(name, path, wire_d)
    return s3d.at(spring, ry=90, x=-length / 2)
