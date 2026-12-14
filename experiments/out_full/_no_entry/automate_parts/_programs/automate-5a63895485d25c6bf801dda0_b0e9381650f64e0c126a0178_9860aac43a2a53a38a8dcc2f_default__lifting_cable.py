import math

import sand3d as s3d


def lifting_cable_alone():
    b0 = lifting_cable_body()
    return s3d.assembly("lifting_cable_alone", b0)


def lifting_cable_body():
    return s3d.group(
        "lifting_cable_body",
        s3d.transform(lifting_cable("lifting_cable"), x=0, y=0, z=176.59, rx=0, ry=0, rz=0),
    )


def lifting_cable(name, length=770.16, thickness=2.55, height=353.17):
    return cable_outline(name, length, thickness, height)


def cable_outline(name, length, thickness, height):
    arch = s3d.spline(
        [
            (-length / 2, height * 0.405),
            (-length * 0.27, height * 0.482),
            (0, height * 0.5),
            (length * 0.22, height * 0.453),
            (length * 0.36, height * 0.337),
            (length * 0.44, height * 0.14),
            (length * 0.477, -height * 0.13),
            (length * 0.495, -height * 0.375),
        ],
        tangents=((1, 0), (0, -1)),
    )
    stem = s3d.spline([(-length / 2, height * 0.29), (-length / 2, height * 0.405)])
    loop = s3d.spline(
        [
            (length * 0.495, -height * 0.375),
            (length * 0.48, -height * 0.461),
            (length * 0.43, -height * 0.495),
            (length * 0.377, -height * 0.483),
            (length * 0.375, -height * 0.44),
            (length * 0.401, -height * 0.371),
            (length * 0.45, -height * 0.344),
            (length * 0.491, -height * 0.346),
        ],
        tangents=((0, -1), (1, 0)),
    )
    main = s3d.extrude(name, s3d.stroke(arch, thickness), thickness, both=True)
    tail = s3d.extrude("tail", s3d.stroke(stem, thickness), thickness, both=True)
    eye = s3d.extrude("return", s3d.stroke(loop, thickness), thickness, both=True)
    return s3d.at(s3d.join(main, tail, eye), rx=90)
