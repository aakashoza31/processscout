import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def wheel(
    name,
    d=127,
    thickness=14,
    pin_d=5,
    pin_length=10,
    bore_d=28.88,
    inner_d=18.88,
    hub_d=32.88,
    flange_t=4,
    relief_depth=1,
    rim_width=6,
    spoke_angle=1,
    count=10,
):
    front = thickness / 2
    rear = front - flange_t
    hub_length = pin_d
    hub_rear = -relief_depth
    plate = s3d.at(s3d.extrude(name, s3d.circle(d), flange_t), rx=90, y=front)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_length), rx=90, y=hub_rear + hub_length)
    plate = s3d.join(plate, hub)
    plate = centre_bores(plate, inner_d, bore_d, front, thickness, pin_d)
    plate = rear_reliefs(
        plate, hub_d / 2, d / 2 - rim_width, rear, relief_depth, count, spoke_angle
    )
    pins = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), pin_length, both=True),
        on=s3d.ring(
            count,
            d / 2 - (thickness - pin_length) + relief_depth,
            start=90,
            on=s3d.Frame((0, rear - pin_length / 2, 0), normal=(0, 1, 0)),
        ),
    )
    return s3d.join(plate, pins)


def centre_bores(ob, inner_d, bore_d, front, length, counter_depth):
    face = s3d.Frame((0, front, 0), normal=(0, 1, 0))
    return s3d.hole(ob, inner_d, on=face, depth=length, cbore=(bore_d, counter_depth))


def rear_reliefs(ob, inner_r, outer_r, rear, depth, count, spoke_angle):
    half_gap = spoke_angle / 2
    sector = 360 / count
    profile = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=outer_r, start=half_gap, end=sector - half_gap),
            s3d.arc(center=(0, 0), r=inner_r, start=sector - half_gap, end=half_gap),
        ]
    )
    return s3d.pocket(
        ob,
        profile,
        depth=depth,
        on=s3d.ring(count, 0, start=90, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0))),
    )
