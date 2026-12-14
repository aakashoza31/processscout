import math

import sand3d as s3d


def elbow_hub_alone():
    b0 = elbow_hub_body()
    return s3d.assembly("elbow_hub_alone", b0)


def elbow_hub_body():
    return s3d.group(
        "elbow_hub_body",
        s3d.transform(elbow_hub("elbow_hub"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def elbow_hub(name, length=20, outer_d=30, bore_d=10, width=26.18):
    radius = outer_d / 2
    axis_y = width / 2 - radius
    hub = s3d.at(s3d.extrude(name, s3d.circle(outer_d), length, both=True), ry=90, y=axis_y)
    hub = trim_flat(hub, length, outer_d, -width / 2)
    hub = drill_bore(hub, bore_d, length, axis_y)
    return hub


def trim_flat(hub, length, diameter, flat_y):
    tool = s3d.extrude("flat_tool", s3d.rect(length * 2, diameter), diameter * 2, both=True)
    tool = s3d.at(tool, y=flat_y - diameter / 2)
    return s3d.cut(hub, tool)


def drill_bore(hub, diameter, length, axis_y):
    return s3d.hole(hub, diameter, on=s3d.Frame((length / 2, axis_y, 0), normal=(1, 0, 0)))
