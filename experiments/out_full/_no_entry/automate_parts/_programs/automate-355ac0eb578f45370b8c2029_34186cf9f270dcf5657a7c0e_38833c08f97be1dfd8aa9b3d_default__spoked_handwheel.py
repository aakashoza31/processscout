import math

import sand3d as s3d


def spoked_handwheel_alone():
    b0 = spoked_handwheel_body()
    return s3d.assembly("spoked_handwheel_alone", b0)


def spoked_handwheel_body():
    return s3d.group(
        "spoked_handwheel_body",
        s3d.transform(spoked_handwheel("spoked_handwheel"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def spoked_handwheel(name, outer_d=200, bore_d=150, thickness=40, hub_d=20):
    inner_r = bore_d / 2
    hub_r = hub_d / 2
    spoke_w = thickness / 4
    spoke_l = inner_r - hub_r + 2
    spoke_center = (inner_r + hub_r) / 2
    rim = s3d.extrude("rim", s3d.circle(outer_d), thickness)
    s3d.hole(rim, bore_d)
    spoke = s3d.at(s3d.extrude("spoke", s3d.rect(spoke_l, spoke_w), thickness), x=spoke_center)
    left = s3d.transform(s3d.copy(spoke), mirror="x")
    cross = s3d.transform(s3d.copy(spoke), rz=90)
    cross_left = s3d.transform(s3d.copy(left), rz=90)
    wheel = s3d.join(rim, spoke, left, cross, cross_left)
    hub = s3d.extrude("hub", s3d.circle(hub_d), thickness)
    s3d.hole(hub, 6.34)
    wheel = s3d.join(wheel, hub)
    return s3d.transform(wheel, z=-20)
