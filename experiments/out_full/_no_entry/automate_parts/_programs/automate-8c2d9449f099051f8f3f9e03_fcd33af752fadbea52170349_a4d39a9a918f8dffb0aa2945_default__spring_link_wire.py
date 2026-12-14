import math

import sand3d as s3d


def spring_link_wire_alone():
    b0 = spring_link_wire_body()
    return s3d.assembly("spring_link_wire_alone", b0)


def spring_link_wire_body():
    return s3d.group(
        "spring_link_wire_body",
        s3d.transform(spring_link_wire("spring_link_wire"), x=0, y=0, z=3.5, rx=0, ry=0, rz=0),
    )


def spring_link_wire(name, length=462.37, thickness=6.35, height=6.99):
    path = s3d.spline([(-length / 2, 0, 0), (length / 2, 0, 0)])
    return s3d.wire(name, path, thickness)
