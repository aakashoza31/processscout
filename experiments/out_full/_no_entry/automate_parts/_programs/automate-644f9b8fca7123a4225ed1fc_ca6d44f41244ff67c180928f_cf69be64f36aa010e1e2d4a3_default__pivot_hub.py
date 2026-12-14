import math

import sand3d as s3d


def pivot_hub_alone():
    b0 = pivot_hub_body()
    return s3d.assembly("pivot_hub_alone", b0)


def pivot_hub_body():
    return s3d.group(
        "pivot_hub_body",
        s3d.transform(pivot_hub("pivot_hub"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def pivot_hub(name, w=49.97, d=29.95, h=20, bore_d=9.88, side_d=15, side_len=22.29):
    hub = s3d.at(s3d.extrude(name, s3d.circle(d), h, both=True), x=-10.01)
    tube = s3d.at(
        s3d.extrude("side_tube", s3d.circle(side_d), side_len, both=True),
        x=13.84,
        y=0.42,
        z=-0.61,
        ry=90,
    )
    s3d.join(hub, tube)
    s3d.hole(hub, bore_d, depth=15, on=s3d.Frame((-10.01, 0, 10)))
    s3d.hole(hub, 10, depth=21.04, on=s3d.Frame((24.985, 0.42, -0.61), normal=(1, 0, 0)))
    return hub
