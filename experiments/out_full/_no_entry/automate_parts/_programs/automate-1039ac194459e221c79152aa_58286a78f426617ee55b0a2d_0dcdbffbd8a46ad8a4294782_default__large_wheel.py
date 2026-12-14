import math

import sand3d as s3d


def large_wheel_alone():
    b0 = large_wheel_body()
    return s3d.assembly("large_wheel_alone", b0)


def large_wheel_body():
    return s3d.group(
        "large_wheel_body",
        s3d.transform(large_wheel("large_wheel"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def large_wheel(
    name,
    outer_d=39.5,
    bore_d=17.3,
    core_d=3.57,
    shaft_d=6.25,
    height=25,
    hub_height=17,
    bore_depth=13,
):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(outer_d), hub_height), z=height / 2 - hub_height)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(shaft_d), height - hub_height), z=-height / 2)
    wheel = s3d.join(wheel, stem)
    wheel = stepped_bore(wheel, core_d, bore_d, bore_depth)
    return wheel


def stepped_bore(wheel, core_d, bore_d, bore_depth):
    wheel = s3d.hole(wheel, core_d, on=wheel.face("top"))
    return s3d.hole(wheel, bore_d, depth=bore_depth, on=wheel.face("top"))
