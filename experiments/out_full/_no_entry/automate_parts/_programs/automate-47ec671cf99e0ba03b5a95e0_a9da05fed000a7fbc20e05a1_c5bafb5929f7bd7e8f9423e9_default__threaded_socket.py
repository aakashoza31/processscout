import math

import sand3d as s3d


def threaded_socket_alone():
    b0 = threaded_socket_body()
    return s3d.assembly("threaded_socket_alone", b0)


def threaded_socket_body():
    return s3d.group(
        "threaded_socket_body",
        s3d.transform(threaded_socket("threaded_socket"), x=0, y=0, z=11.1, rx=0, ry=0, rz=0),
    )


def threaded_socket(
    name,
    d=48,
    barrel_d=39,
    bore_d=30,
    height=18,
    barrel_h=15,
    datum=0.33,
    pitch=5,
    groove_d=2.2,
    mouth_d=32,
    thread_phase=2,
):
    flange_h = height - barrel_h
    bottom = datum - height / 2
    base = s3d.at(s3d.extrude(name, s3d.circle(d), flange_h), z=bottom)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(barrel_d), barrel_h), z=bottom + flange_h)
    s3d.join(base, barrel)
    socket_bore(base, bore_d, mouth_d)
    thread_groove(base, bore_d, pitch, height, groove_d, bottom, thread_phase)
    return base


def socket_bore(ob, diameter, mouth):
    s3d.hole(ob, diameter, on=ob.face("top"), csk=(mouth, 90))
    s3d.hole(ob, diameter, on=ob.face("bottom"), csk=(mouth, 90))


def thread_groove(ob, diameter, pitch, height, width, bottom, phase):
    tool = s3d.wire("thread groove", s3d.helix(diameter, pitch, height + 2 * pitch), width)
    tool = s3d.at(tool, z=bottom - pitch / 2 - phase)
    s3d.cut(ob, tool)
