import math

import sand3d as s3d


def rail_alone():
    b0 = rail_body()
    return s3d.assembly("rail_alone", b0)


def rail_body():
    return s3d.group(
        "rail_body",
        s3d.transform(rail("rail"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def rail(name, length=245, width=12, height=8, hole_d=6, pitch=25):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.hole(body, hole_d, depth=3.5, on=s3d.grid(10, 1, pitch))
    small = [
        s3d.Frame((-112.5, 0, -2.25)),
        s3d.Frame((-87.5, 0, -2.25)),
        s3d.Frame((-62.5, 0, -2.25)),
        s3d.Frame((-37.5, 0, -2.25)),
        s3d.Frame((-12.5, 0, -2.25)),
        s3d.Frame((12.5, 0, -2.25)),
        s3d.Frame((37.5, 0, -2.25)),
        s3d.Frame((62.5, 0, -2.25)),
        s3d.Frame((87.5, 0, -2.25)),
        s3d.Frame((112.5, 0, -2.25)),
    ]
    s3d.hole(body, 3.5, depth=3.5, on=small)
    cross = [s3d.Frame((0, -6, 1), normal=(1, 0, 0)), s3d.Frame((0, 6, 1), normal=(1, 0, 0))]
    s3d.hole(body, 2, depth=length, on=cross)
    return body
