import math

import sand3d as s3d


def left_handle_alone():
    b0 = left_handle_body()
    return s3d.assembly("left_handle_alone", b0)


def left_handle_body():
    return s3d.group(
        "left_handle_body",
        s3d.transform(left_handle("left_handle"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def left_handle(name, width=20.4, length=78.04, thick=10, wall=2.5):
    section_width = thick - 0.9
    path = handle_path(width, length, 0)
    ob = s3d.sweep(name, s3d.rect(section_width, thick, r=wall), path)
    ob = s3d.fillet(ob, wall, edges="start")
    return hollow_handle(
        ob, handle_path(width, length, wall), thick - 1 - 2 * wall, thick / 2, wall / 10
    )


def handle_path(width, length, inset):
    return s3d.spline(
        [
            (0, -length / 2 + 1 + inset, 0),
            (-3.1, -length * 0.30 + 1, 0),
            (-5.9, -length * 0.02 + 1, 0),
            (0, length * 0.27 + 1, 0),
            (width / 2 - 3.5 + inset * 0.56, length / 2 - 1.8 + inset * 0.83, 0),
        ],
        tangents=((0, 1, 0), (0.56, 0.83, 0)),
    )


def hollow_handle(ob, path, width, height, offset):
    tool = s3d.sweep("channel", s3d.rect(width, height), path)
    return s3d.cut(ob, s3d.transform(tool, x=offset))
