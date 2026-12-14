import math

import sand3d as s3d


def pyramid_rotor_alone():
    b0 = pyramid_rotor_body()
    return s3d.assembly("pyramid_rotor_alone", b0)


def pyramid_rotor_body():
    return s3d.group(
        "pyramid_rotor_body",
        s3d.transform(pyramid_rotor("pyramid_rotor"), x=0, y=0, z=32.61, rx=0, ry=0, rz=0),
    )


def pyramid_rotor(name, w=80, d=69.28, h=65.22):
    inradius = d / 3
    outline = s3d.polygon(3, w * 2 / math.sqrt(3))
    solid = s3d.extrude(name, outline, h, taper=math.degrees(math.atan(inradius / h)))
    return s3d.at(solid, ry=180, rz=270, y=-d / 6, z=h / 2)
