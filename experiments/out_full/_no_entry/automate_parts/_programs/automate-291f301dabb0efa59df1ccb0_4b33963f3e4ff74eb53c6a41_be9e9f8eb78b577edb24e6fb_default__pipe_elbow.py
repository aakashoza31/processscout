import math

import sand3d as s3d


def pipe_elbow_alone():
    b0 = pipe_elbow_body()
    return s3d.assembly("pipe_elbow_alone", b0)


def pipe_elbow_body():
    return s3d.group(
        "pipe_elbow_body",
        s3d.transform(pipe_elbow("pipe_elbow"), x=0, y=0, z=15.34, rx=0, ry=0, rz=0),
    )


def pipe_elbow(
    name,
    outer_d=30.68,
    bore_d=28.65,
    length=23.11,
    bend_d=26.92,
    bend_bore=24.89,
    bend_r=15.28,
    socket_offset=12.65,
    shoulder=1.88,
    neck=0.37,
):
    centre = bend_r - socket_offset
    reach = centre + neck + shoulder
    path = [
        (-socket_offset, -reach, 0),
        (-socket_offset, socket_offset, 0),
        (reach, socket_offset, 0),
    ]
    bend = s3d.wire(name, path, bend_d, fillet=bend_r)
    socket = elbow_socket(name + "_socket", outer_d, bend_d, length, shoulder, neck)
    socket = s3d.at(socket, x=centre, y=socket_offset, ry=90)
    twin = s3d.transform(s3d.copy(socket), mirror="x")
    twin = s3d.transform(twin, rz=90)
    body = s3d.join(bend, socket, twin)
    passage = s3d.wire(name + "_passage", path, bend_bore, fillet=bend_r)
    body = s3d.cut(body, passage)
    return socket_bores(body, bore_d, bend_bore, length, shoulder, socket_offset, reach)


def elbow_socket(name, outer_d, bend_d, length, shoulder, neck):
    profile = s3d.poly(
        [
            (0, 0),
            (bend_d / 2, 0),
            (bend_d / 2, neck),
            (outer_d / 2, neck + shoulder),
            (outer_d / 2, neck + shoulder + length),
            (0, neck + shoulder + length),
        ]
    )
    return s3d.revolve(name, profile)


def socket_bores(body, bore_d, bend_bore, length, shoulder, offset, reach):
    end = reach + length
    frame = s3d.Frame((end, offset, 0), normal=(1, 0, 0))
    s3d.hole(body, bore_d, on=frame, depth=length)
    frame_y = s3d.Frame((-offset, -end, 0), normal=(0, -1, 0))
    s3d.hole(body, bore_d, on=frame_y, depth=length)
    transition = s3d.revolve(
        "bore_transition",
        s3d.poly([(0, -shoulder), (bend_bore / 2, -shoulder), (bore_d / 2, 0), (0, 0)]),
    )
    transition = s3d.at(transition, x=reach, y=offset, ry=90)
    twin = s3d.transform(s3d.copy(transition), mirror="x")
    twin = s3d.transform(twin, rz=90)
    return s3d.cut(body, transition, twin)
