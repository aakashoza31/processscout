import math

import sand3d as s3d


def servo_link_alone():
    b0 = servo_link_body()
    return s3d.assembly("servo_link_alone", b0)


def servo_link_body():
    return s3d.group(
        "servo_link_body",
        s3d.transform(servo_link("servo_link"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def servo_link(name, w=15, t=1, h=70, bore_d=4.32):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    drill_bores(plate, bore_d, t, h)
    return plate


def drill_bores(plate, d, t, h):
    start = s3d.local(plate, 0, -t / 2, 26.5, rx=90)
    s3d.hole(plate, d, on=s3d.grid(1, 2, 0, 9, on=start))
