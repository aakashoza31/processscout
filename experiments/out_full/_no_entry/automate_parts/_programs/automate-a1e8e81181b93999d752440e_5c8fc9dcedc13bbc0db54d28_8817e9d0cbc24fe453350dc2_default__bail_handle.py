import math

import sand3d as s3d


def bail_handle_alone():
    b0 = bail_handle_body()
    return s3d.assembly("bail_handle_alone", b0)


def bail_handle_body():
    return s3d.group(
        "bail_handle_body",
        s3d.transform(bail_handle("bail_handle"), x=0, y=0, z=30.19, rx=0, ry=0, rz=0),
    )


def bail_handle(name, width=116.96, height=52.8, rod=6.35, bend=3.18):
    path = [
        (width / 2, 0, -height / 2),
        (width / 2, 0, height / 2),
        (-width / 2, 0, height / 2),
        (-width / 2, 0, -height / 2),
    ]
    return s3d.wire(name, path, rod, closed=True, fillet=bend)
