import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def wheel(name, width=35, diameter=50, wall=2.5, recess=30, hub=13, bore=10):
    r = diameter / 2
    front = width / 2
    shoulder = front - 2 * wall
    back = shoulder - 4 * wall
    end = back - 2 * wall
    inner = r - wall
    diagonal = wall * math.sqrt(2)
    corner = inner - diagonal
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (recess / 2, end),
                (r - 2 * wall, end),
                (r, back),
                (r, shoulder),
                (r - 2 * wall, front),
                (recess / 2, front),
                (recess / 2, shoulder),
                (0, shoulder),
                (0, shoulder - wall),
                (recess / 2 + wall, shoulder - wall),
                (recess / 2 + wall, front - wall),
                (corner, front - wall),
                (inner, front - wall - diagonal),
                (inner, end + wall + diagonal),
                (corner, end + wall),
                (recess / 2 + wall, end + wall),
                (recess / 2 + wall, back + wall),
                (0, back + wall),
                (0, back),
                (bore / 2, back),
                (bore / 2, -front),
                (hub / 2, -front),
                (hub / 2, back),
                (recess / 2, back),
            ]
        ),
    )
    return s3d.at(body, ry=90)
