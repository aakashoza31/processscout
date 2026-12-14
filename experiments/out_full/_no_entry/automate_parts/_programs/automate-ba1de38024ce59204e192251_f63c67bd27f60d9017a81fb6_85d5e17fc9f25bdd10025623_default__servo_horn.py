import math

import sand3d as s3d


def servo_horn_alone():
    b0 = servo_horn_body()
    return s3d.assembly("servo_horn_alone", b0)


def servo_horn_body():
    return s3d.group(
        "servo_horn_body",
        s3d.transform(servo_horn("servo_horn"), x=0, y=0, z=1.95, rx=0, ry=0, rz=0),
    )


def servo_horn(
    name,
    length=19.5,
    width=6.9,
    height=3.9,
    tip_d=4.01,
    arm_t=1.5,
    pitch=1.96,
    hole_d=1.2,
    bore_d=1.5,
    recess_d=4.65,
    socket_d=5,
    recess_depth=1,
    socket_depth=1.85,
    side_slope=0.06,
):
    hub_x = (width - length) / 2
    tip_x = (length - tip_d) / 2
    top = height / 2
    root_d = tip_d + 2 * (tip_x - hub_x) * side_slope
    hub = s3d.at(s3d.extrude(name, s3d.circle(width), height, both=True), x=hub_x)
    arm = tapered_arm("arm", hub_x, tip_x, root_d, tip_d, arm_t)
    s3d.at(arm, z=top - arm_t)
    s3d.join(hub, arm)
    arm_holes(hub, hole_d, pitch, tip_x, top)
    stepped_bore(hub, hub_x, height, bore_d, recess_d, recess_depth, socket_d, socket_depth)
    return hub


def tapered_arm(name, root_x, end_x, root_d, end_d, thickness):
    profile = s3d.poly(
        [
            (root_x, -root_d / 2),
            (end_x, -end_d / 2),
            s3d.arc(center=(end_x, 0), r=end_d / 2, start=270, end=450),
            (root_x, root_d / 2),
        ]
    )
    return s3d.extrude(name, profile, thickness)


def arm_holes(ob, diameter, pitch, tip_x, top):
    frames = s3d.grid(6, 1, pitch, on=s3d.Frame((tip_x - pitch * 5 / 2, 0, top)))
    return s3d.hole(ob, diameter, on=frames)


def stepped_bore(ob, x, height, bore_d, recess_d, recess_depth, socket_d, socket_depth):
    s3d.hole(ob, bore_d, on=s3d.Frame((x, 0, height / 2)), cbore=(recess_d, recess_depth))
    return s3d.hole(
        ob, socket_d, depth=socket_depth, on=s3d.Frame((x, 0, -height / 2), normal=(0, 0, -1))
    )
