import math

import sand3d as s3d


def small_spoked_wheel_alone():
    b0 = small_spoked_wheel_body()
    return s3d.assembly("small_spoked_wheel_alone", b0)


def small_spoked_wheel_body():
    return s3d.group(
        "small_spoked_wheel_body",
        s3d.transform(small_spoked_wheel("small_spoked_wheel"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def small_spoked_wheel(name, d=100, t=1.59, bore_d=6.1, hub_d=12.45, inner_d=93.65, spoke_w=3.2):
    rim = s3d.extrude("rim", s3d.circle(d), t, both=True)
    s3d.hole(rim, inner_d)
    spoke_len = (inner_d - hub_d) / 2
    spoke = s3d.extrude("spoke", s3d.rect(spoke_w, spoke_len), t, both=True)
    spoke = s3d.at(spoke, y=hub_d / 2 + spoke_len / 2)
    spoke_b = s3d.transform(s3d.copy(spoke), rz=120)
    spoke_c = s3d.transform(s3d.copy(spoke), rz=240)
    hub = s3d.extrude("hub", s3d.circle(hub_d), t, both=True)
    wheel = s3d.join(rim, spoke, spoke_b, spoke_c, hub)
    s3d.hole(wheel, bore_d)
    return s3d.at(wheel, rx=90)
