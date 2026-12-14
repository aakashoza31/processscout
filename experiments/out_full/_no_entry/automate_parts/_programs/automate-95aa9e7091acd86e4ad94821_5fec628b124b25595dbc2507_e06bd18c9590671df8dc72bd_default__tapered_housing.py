import math

import sand3d as s3d


def tapered_housing_alone():
    b0 = tapered_housing_body()
    return s3d.assembly("tapered_housing_alone", b0)


def tapered_housing_body():
    return s3d.group(
        "tapered_housing_body",
        s3d.transform(tapered_housing("tapered_housing"), x=0, y=0, z=809.14, rx=0, ry=0, rz=0),
    )


def tapered_housing(name, width=2127.91, depth=1000, height=1618.28, top_width=1000, wall=100):
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (top_width / 2, height / 2),
            (-top_width / 2, height / 2),
        ]
    )
    housing = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    return open_front(housing, wall)


def open_front(housing, wall):
    return s3d.shell(housing, wall, open="-Y")
