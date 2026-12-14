import math

import sand3d as s3d


def spoked_handwheel_alone():
    b0 = spoked_handwheel_body()
    return s3d.assembly("spoked_handwheel_alone", b0)


def spoked_handwheel_body():
    return s3d.group(
        "spoked_handwheel_body",
        s3d.transform(spoked_handwheel("spoked_handwheel"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def spoked_handwheel(
    name,
    outer_d=122.5,
    thickness=12,
    rim_inner_d=100,
    hub_d=20,
    bore_d=8,
    plate_t=9,
    spoke_w=10,
    spoke_angle=78,
    socket_d=12,
):
    wheel = s3d.extrude(name, s3d.circle(outer_d), plate_t)
    wheel = s3d.at(wheel, z=-thickness / 2)
    wheel = s3d.hole(wheel, rim_inner_d)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), plate_t), z=-thickness / 2)
    wheel = s3d.join(
        wheel, hub, make_spokes(rim_inner_d / 2, spoke_w, plate_t, -thickness / 2, spoke_angle)
    )
    wheel = s3d.hole(wheel, bore_d)
    wheel = s3d.pocket(
        wheel,
        s3d.polygon(6, socket_d),
        depth=plate_t - (thickness - plate_t),
        on=s3d.Frame((0, 0, plate_t - thickness / 2)),
    )
    return wheel


def make_spokes(radius, width, height, base, angle):
    tool = s3d.at(s3d.extrude("spoke", s3d.rect(radius, width), height), x=radius / 2, z=base)
    return s3d.at(tool, on=s3d.ring(3, 0, start=angle))
