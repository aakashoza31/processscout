import math

import sand3d as s3d


def cream_jar_alone():
    b0 = cream_jar_body()
    return s3d.assembly("cream_jar_alone", b0)


def cream_jar_body():
    return s3d.group(
        "cream_jar_body",
        s3d.transform(cream_jar("cream_jar"), x=0, y=0, z=27.5, rx=0, ry=0, rz=0),
    )


def cream_jar(name, diameter=62.5, height=55, wall=3.5, floor=5.5):
    r = diameter / 2
    z = height / 2
    inner = r - wall
    outline = [
        (0, -z),
        (r - 7, -z),
        (r - 5, -z + 1),
        (r - 3, -z + 4),
        (r - 1, -z + 8),
        (r, -z + 10),
        (r, z - 1),
        (r - 1, z),
        (inner + 1, z),
        (inner, z - 1),
        (inner, -z + floor + 8),
        (inner - 1, -z + floor + 4),
        (inner - 4, -z + floor + 1),
        (inner - 8, -z + floor),
        (0, -z + floor),
    ]
    return s3d.revolve(name, outline)
