import math

import sand3d as s3d


def pull_handle_alone():
    b0 = pull_handle_body()
    return s3d.assembly("pull_handle_alone", b0)


def pull_handle_body():
    return s3d.group(
        "pull_handle_body",
        s3d.transform(pull_handle("pull_handle"), x=0, y=0, z=4.12, rx=0, ry=0, rz=0),
    )


def pull_handle(name, width=98.78, height=34.75, diameter=7.94, bore_d=4.17, bore_depth=12.7):
    half = 44.45
    end_y = 16.92
    bore_y = 10.57
    bottom_y = -12.43
    radius = diameter / 2
    bend_x = half - radius
    bend_y = bottom_y + radius
    path = [
        (-half, end_y, 0),
        (-half, bend_y, 0),
        (-bend_x, bottom_y, 0),
        (bend_x, bottom_y, 0),
        (half, bend_y, 0),
        (half, end_y, 0),
    ]
    handle = s3d.wire(name, path, diameter, fillet=radius)
    s3d.hole(
        handle,
        bore_d,
        on=[
            s3d.Frame((-half, bore_y, 0), normal=(0, 1, 0)),
            s3d.Frame((half, bore_y, 0), normal=(0, 1, 0)),
        ],
        depth=bore_depth,
    )
    return handle
