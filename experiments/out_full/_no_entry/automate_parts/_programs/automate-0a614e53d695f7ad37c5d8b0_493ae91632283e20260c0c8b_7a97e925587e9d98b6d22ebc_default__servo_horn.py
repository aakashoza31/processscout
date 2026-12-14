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
    *,
    length=19.5,
    hub_d=6.9,
    height=3.9,
    tip_d=4.01,
    arm_t=1.5,
    hub_x=-6.3,
    hole_d=1.2,
    pitch=1.96,
    bore_d=1.5,
    upper_d=4.65,
    lower_d=5,
    upper_depth=1,
    lower_depth=1.85,
    slope=0.06,
):
    tip_x = length / 2 - tip_d / 2
    root_r = tip_d / 2 + slope * (tip_x - hub_x)
    outline = s3d.poly(
        [
            (hub_x, -root_r),
            (tip_x, -tip_d / 2),
            s3d.arc(center=(tip_x, 0), r=tip_d / 2, start=270, end=450),
            (hub_x, root_r),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, arm_t, both=True), z=(height - arm_t) / 2)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), height, both=True), x=hub_x)
    part = s3d.join(arm, hub)
    arm_holes(part, hole_d, pitch, tip_x, height)
    hub_bores(part, hub_x, height, bore_d, upper_d, lower_d, upper_depth, lower_depth)
    return part


def arm_holes(part, diameter, pitch, tip_x, height):
    frames = s3d.grid(6, 1, pitch, on=s3d.Frame(origin=(tip_x - pitch * 5 / 2, 0, height / 2)))
    return s3d.hole(part, diameter, on=frames)


def hub_bores(part, x, height, bore_d, upper_d, lower_d, upper_depth, lower_depth):
    top = s3d.Frame(origin=(x, 0, height / 2))
    bottom = s3d.Frame(origin=(x, 0, -height / 2), normal=(0, 0, -1))
    s3d.hole(part, bore_d, on=top)
    s3d.hole(part, upper_d, depth=upper_depth, on=top)
    s3d.hole(part, lower_d, depth=lower_depth, on=bottom)
    return part
