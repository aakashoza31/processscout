import math

import sand3d as s3d


def spoked_wheel_alone():
    b0 = spoked_wheel_body()
    return s3d.assembly("spoked_wheel_alone", b0)


def spoked_wheel_body():
    return s3d.group(
        "spoked_wheel_body",
        s3d.transform(spoked_wheel("spoked_wheel"), x=0, y=0, z=2.25, rx=0, ry=0, rz=0),
    )


def spoked_wheel(
    name,
    outer_d=49.28,
    thickness=4.5,
    rim_d=40.81,
    rim_inner_d=34.81,
    hub_d=12.2,
    bore_d=6.2,
    spoke_w=3,
    lug_w=4.5,
    corner_r=1.5,
):
    wheel = s3d.extrude(name, s3d.circle(rim_d), thickness, both=True)
    s3d.hole(wheel, rim_inner_d)
    hub = s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True)
    s3d.join(wheel, hub)
    add_spokes(wheel, rim_d, spoke_w, thickness)
    add_lugs(wheel, outer_d, rim_d, lug_w, corner_r, thickness)
    s3d.hole(wheel, bore_d)
    return wheel


def add_spokes(wheel, rim_d, width, thickness):
    spoke = s3d.at(
        s3d.extrude("spoke", s3d.rect(rim_d / 2, width), thickness, both=True), x=rim_d / 4
    )
    s3d.join(wheel, s3d.at(spoke, on=s3d.ring(8, 0)))


def add_lugs(wheel, outer_d, rim_d, width, radius, thickness):
    length = (outer_d - rim_d) / 2 + radius
    lug = s3d.extrude("lug", s3d.rect(length, width, r=radius), thickness, both=True)
    lugs = s3d.at(lug, on=s3d.ring(8, (outer_d - length) / 2))
    s3d.join(wheel, lugs)
