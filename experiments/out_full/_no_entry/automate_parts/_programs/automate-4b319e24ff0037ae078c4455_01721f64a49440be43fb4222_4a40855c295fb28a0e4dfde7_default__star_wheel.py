import math

import sand3d as s3d


def star_wheel_alone():
    b0 = star_wheel_body()
    return s3d.assembly("star_wheel_alone", b0)


def star_wheel_body():
    return s3d.group(
        "star_wheel_body",
        s3d.transform(star_wheel("star_wheel"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def star_wheel(
    name,
    diameter=250,
    thickness=25,
    bore_d=102,
    notch_width=75,
    notch_floor=85,
    corner_r=10,
    edge_r=5,
    center_y=-6.04,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    wheel = notch_pattern(wheel, diameter, thickness, notch_width, notch_floor, corner_r)
    s3d.hole(wheel, bore_d)
    s3d.fillet(wheel, edge_r, edges="top bottom")
    return s3d.at(wheel, y=center_y)


def notch_pattern(wheel, diameter, thickness, width, floor, radius):
    tool = s3d.extrude("notch", s3d.rect(diameter, width), thickness * 2, both=True)
    tools = s3d.at(tool, on=s3d.ring(5, floor + diameter / 2, start=270))
    s3d.cut(wheel, tools)
    s3d.fillet(wheel, radius, edges="notch.side")
    return wheel
