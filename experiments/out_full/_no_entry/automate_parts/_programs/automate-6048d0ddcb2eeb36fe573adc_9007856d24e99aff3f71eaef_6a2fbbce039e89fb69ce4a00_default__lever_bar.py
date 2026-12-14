import math

import sand3d as s3d


def lever_bar_alone():
    b0 = lever_bar_body()
    return s3d.assembly("lever_bar_alone", b0)


def lever_bar_body():
    return s3d.group(
        "lever_bar_body",
        s3d.transform(lever_bar("lever_bar"), x=0, y=0, z=2.72, rx=0, ry=0, rz=0),
    )


def lever_bar(name, length=31.17, thickness=2, height=5.44, bore_d=2.13, bore_x=10.72):
    bar = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(bar, bore_d, on=s3d.local(bar, bore_x, 0, 0, rx=90))
    return bar
