import math

import sand3d as s3d


def square_insert_alone():
    b0 = square_insert_body()
    return s3d.assembly("square_insert_alone", b0)


def square_insert_body():
    return s3d.group(
        "square_insert_body",
        s3d.transform(square_insert("square_insert"), x=0, y=0, z=13.08, rx=0, ry=0, rz=0),
    )


def square_insert(name, size=26.16):
    ob = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    return ob
