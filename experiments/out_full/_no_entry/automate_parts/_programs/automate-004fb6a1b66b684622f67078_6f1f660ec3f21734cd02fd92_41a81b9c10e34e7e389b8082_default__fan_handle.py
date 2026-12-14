import math

import sand3d as s3d


def fan_handle_alone():
    b0 = fan_handle_body()
    return s3d.assembly("fan_handle_alone", b0)


def fan_handle_body():
    return s3d.group(
        "fan_handle_body",
        s3d.transform(fan_handle("fan_handle"), x=0, y=0, z=51.5, rx=0, ry=0, rz=0),
    )


def fan_handle(
    name,
    w=49.25,
    d=30,
    h=103,
    core_w=32,
    core_d=10,
    core_x=-1.8,
    bore_d=18,
    pitch=22,
    screw_d=2.5,
    screw_pitch=35.5,
    bottom=0.45,
    top_drop=8.5,
):
    body = s3d.loft(
        name,
        s3d.station(-h / 2 + bottom, w - 5, d - 1, x=core_x),
        s3d.station(0, w - 4, d, x=core_x),
        s3d.station(h / 2, w, d, x=0),
    )
    body = s3d.split(
        body, s3d.Frame((0, 0, h / 2 - top_drop), normal=(-0.20, 0, -0.98)), keep="above"
    )
    s3d.pocket(body, s3d.rect(core_w, core_d), on=s3d.Frame((core_x, 0, -h / 2), normal=(0, 0, -1)))
    finger_bores(body, w, bore_d, pitch)
    screw_bores(body, h, core_x, screw_d, screw_pitch)
    return body


def finger_bores(body, w, diameter, pitch):
    frame = s3d.Frame((-w / 2 - 4, -20, 5), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=s3d.grid(1, 4, 0, pitch, on=frame))


def screw_bores(body, h, x, diameter, pitch):
    frame = s3d.Frame((x, 0, -h / 2), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=7, on=s3d.grid(2, 1, pitch, on=frame))
