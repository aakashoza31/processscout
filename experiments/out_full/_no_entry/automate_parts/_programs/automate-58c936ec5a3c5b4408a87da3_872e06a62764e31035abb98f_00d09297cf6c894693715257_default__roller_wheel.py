import math

import sand3d as s3d


def roller_wheel_alone():
    b0 = roller_wheel_body()
    return s3d.assembly("roller_wheel_alone", b0)


def roller_wheel_body():
    return s3d.group(
        "roller_wheel_body",
        s3d.transform(roller_wheel("roller_wheel"), x=0, y=0, z=8.66, rx=0, ry=0, rz=0),
    )


def roller_wheel(
    name,
    diameter=16,
    width=5,
    bore_d=5,
    recess_d=14,
    hub_d=7,
    recess_depth=0.5,
    edge_r=0.38,
    cavity_d=10.4,
    cavity_r=1.75,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), width, both=True)
    wheel = s3d.fillet(wheel, edge_r, edges="top")
    wheel = s3d.fillet(wheel, edge_r, edges="bottom")
    wheel = s3d.hole(wheel, bore_d, on=s3d.bbox(wheel, "+Z"))
    wheel = face_recess(wheel, recess_d, hub_d, recess_depth, "+Z")
    wheel = face_recess(wheel, recess_d, hub_d, recess_depth, "-Z")
    wheel = internal_race(wheel, cavity_d, cavity_r)
    return s3d.at(wheel, rx=90)


def face_recess(wheel, diameter, hub, depth, face):
    tool = s3d.extrude("annular_recess", s3d.circle(diameter), depth)
    tool = s3d.hole(tool, hub, on=tool.face("top"))
    tool = s3d.at(tool, on=s3d.bbox(wheel, face), z=-depth)
    return s3d.cut(wheel, tool)


def internal_race(wheel, diameter, radius):
    tool = s3d.at(s3d.torus("internal_race", diameter, radius * 2), z=-radius)
    return s3d.cut(wheel, tool)
