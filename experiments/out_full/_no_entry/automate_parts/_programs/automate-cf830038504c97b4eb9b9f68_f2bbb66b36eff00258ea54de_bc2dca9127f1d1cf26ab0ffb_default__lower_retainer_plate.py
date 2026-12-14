import math

import sand3d as s3d


def lower_retainer_plate_alone():
    b0 = lower_retainer_plate_body()
    return s3d.assembly("lower_retainer_plate_alone", b0)


def lower_retainer_plate_body():
    return s3d.group(
        "lower_retainer_plate_body",
        s3d.transform(
            lower_retainer_plate("lower_retainer_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def lower_retainer_plate(
    name,
    w=152.4,
    d=171.45,
    t=12.7,
    ear_d=38.1,
    bore_d=88.9,
    small_d=19.3,
    outer_d=133.35,
    socket_d=31.75,
):
    cx = -9.525
    lug_y = d / 2 - ear_d / 2
    lug_x = w / 2 - ear_d / 2
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    s3d.at(plate, x=cx)
    lug1 = s3d.at(s3d.extrude("upper_lug", s3d.circle(ear_d), t, both=True), x=cx, y=lug_y)
    lug2 = s3d.at(s3d.extrude("lower_lug", s3d.circle(ear_d), t, both=True), x=cx, y=-lug_y)
    right = s3d.at(s3d.extrude("right_lug", s3d.circle(ear_d), t, both=True), x=lug_x)
    s3d.join(plate, lug1, lug2, right)
    s3d.hole(plate, bore_d, depth=t + 1, on=(cx, 0))
    s3d.hole(plate, small_d, depth=t + 1, on=[(cx, lug_y), (cx, -lug_y)])
    socket = s3d.extrude("socket", s3d.polygon(6, socket_d), t / 2)
    s3d.cut(plate, s3d.at(socket, x=lug_x))
    return plate
