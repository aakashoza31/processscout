import math

import sand3d as s3d


def rod_carriage_alone():
    b0 = rod_carriage_body()
    return s3d.assembly("rod_carriage_alone", b0)


def rod_carriage_body():
    return s3d.group(
        "rod_carriage_body",
        s3d.transform(rod_carriage("rod_carriage"), x=0, y=0, z=22.7, rx=0, ry=0, rz=0),
    )


def rod_carriage(name, width=27.1, depth=10, height=45.4):
    inner = width - 15
    profile = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (-inner / 2, -depth / 2),
            (-inner / 2, depth / 2 - 4),
            (inner / 2, depth / 2 - 4),
            (inner / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, depth / 2),
            (-width / 2, depth / 2),
        ]
    )
    body = s3d.extrude(name, profile, height, both=True)
    holes = s3d.grid(2, 2, width - 7.1, 20, on=s3d.Frame((0, 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(body, 3, on=holes, depth=6)
    return body
