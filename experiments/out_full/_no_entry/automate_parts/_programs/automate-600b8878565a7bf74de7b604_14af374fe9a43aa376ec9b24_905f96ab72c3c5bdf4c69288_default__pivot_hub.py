import math

import sand3d as s3d


def pivot_hub_alone():
    b0 = pivot_hub_body()
    return s3d.assembly("pivot_hub_alone", b0)


def pivot_hub_body():
    return s3d.group(
        "pivot_hub_body",
        s3d.transform(pivot_hub("pivot_hub"), x=0, y=0, z=16.23, rx=0, ry=0, rz=0),
    )


def pivot_hub(name, length=19.95, diameter=30, bore_d=10, center_y=-2.06, flat_y=-13.24):
    hub = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90, y=center_y)
    cap = s3d.at(
        s3d.box("cap_tool", diameter * 2, diameter * 2, length * 2), y=flat_y - diameter, z=-length
    )
    s3d.cut(hub, cap)
    bore_frame = s3d.Frame((0, center_y, 0), normal=(1, 0, 0))
    s3d.hole(hub, bore_d, on=bore_frame)
    return hub
