import math

import sand3d as s3d


def socket_head_screw_alone():
    b0 = socket_head_screw_body()
    return s3d.assembly("socket_head_screw_alone", b0)


def socket_head_screw_body():
    return s3d.group(
        "socket_head_screw_body",
        s3d.transform(socket_head_screw("socket_head_screw"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def socket_head_screw(name, shaft_d=12, length=49.5, head_d=18, head_h=9, thread_d=8.05):
    main = s3d.at(s3d.extrude("main shaft", s3d.circle(shaft_d), length, both=True), rx=90, y=3.75)
    thread = s3d.at(
        s3d.extrude("thread end", s3d.circle(thread_d), 13.31, both=True), rx=90, y=-29.155
    )
    neck = s3d.at(s3d.extrude("neck", s3d.circle(10), 11.55, both=True), rx=90, y=-30.13)
    bridge = s3d.at(s3d.extrude("neck shoulder", s3d.circle(10), 4, both=True), rx=90, y=-22.5)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(thread_d), 1.6, both=True), rx=90, y=-36.7)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_h, both=True), rx=90, y=33)
    body = s3d.join(main, thread, neck, bridge, tip, head)
    socket = s3d.at(s3d.extrude("hex socket", s3d.polygon(6, 6.8), 5), rx=90, y=37.5)
    return s3d.cut(body, socket)
