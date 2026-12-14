import math

import sand3d as s3d


def curved_tube_alone():
    b0 = curved_tube_body()
    return s3d.assembly("curved_tube_alone", b0)


def curved_tube_body():
    return s3d.group(
        "curved_tube_body",
        s3d.transform(curved_tube("curved_tube"), x=0, y=0, z=54.7, rx=0, ry=0, rz=0),
    )


def curved_tube(name, width=92.27, depth=89.15, height=109.41, bend_run=63.53, correction=1.2):
    diameter = depth / 2
    rise = height - diameter / 2
    end_x = width / 2
    start_x = end_x - bend_run
    bottom = -height / 2
    diagonal = math.sqrt(3) / 2
    path = elbow_path(start_x, bottom, bend_run, rise, diagonal, correction)
    return s3d.sweep(name, s3d.circle(diameter), path)


def elbow_path(start_x, bottom, run, rise, diagonal, correction):
    return s3d.spline(
        [
            (start_x, 0, bottom),
            (start_x + run * (1 - diagonal) - correction, 0, bottom + rise / 2),
            (start_x + run / 2, 0, bottom + rise * diagonal - correction),
            (start_x + run, 0, bottom + rise),
        ],
        tangents=((0, 0, 1), (1, 0, 0)),
    )
