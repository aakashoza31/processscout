import math

import sand3d as s3d


def clamp_bar_alone():
    b0 = clamp_bar_body()
    return s3d.assembly("clamp_bar_alone", b0)


def clamp_bar_body():
    return s3d.group(
        "clamp_bar_body",
        s3d.transform(clamp_bar("clamp_bar"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def clamp_bar(name, w=146.05, d=19.05, h=76.2, opening=25.4, pitch=41.275):
    bar = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(bar, opening, on=s3d.local(bar, x=-pitch, rx=90))
    square_opening(bar, opening, pitch, d)
    triangular_opening(bar, opening, d)
    return bar


def square_opening(bar, size, x, depth):
    s3d.pocket(bar, s3d.rect(size, size), depth=depth, on=s3d.local(bar, x=x, y=-depth / 2, rx=90))


def triangular_opening(bar, width, depth):
    radius = width / math.sqrt(3)
    triangle = s3d.extrude("triangle_tool", s3d.polygon(3, 2 * radius), depth * 2, both=True)
    triangle = s3d.transform(triangle, rz=90)
    triangle = s3d.transform(triangle, rx=90, z=(radius - width) / 2)
    s3d.cut(bar, triangle)
