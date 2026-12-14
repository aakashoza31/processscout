import math
import sand3d as s3d


def telescoping_elbow_assembly():
    fixed_elbow = fixed_elbow_body()
    sliding_elbow = elbow(fixed_elbow, "sliding_elbow", x=-12.06, y=29.27, z=45.96, rx=54.58, ry=85.4, rz=169.69)
    return s3d.assembly("telescoping_elbow_assembly", fixed_elbow, sliding_elbow)


def elbow(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_elbow = s3d.at(sliding_elbow_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_elbow, frame, kind="prismatic", range=(0, 97.3))
    s3d.joint(f"{name}_spin", sliding_elbow, frame, kind="continuous")
    return sliding_elbow


def fixed_elbow_body():
    pipe_elbow_1 = pipe_elbow("pipe_elbow_1")
    pipe_elbow_1 = s3d.transform(pipe_elbow_1, x=-20, y=44.32, z=34.12, rx=144.58, ry=85.4, rz=169.69)
    return s3d.group("fixed_elbow", pipe_elbow_1)


def sliding_elbow_body(name):
    piece = pipe_elbow(f"{name}_piece")
    piece = s3d.transform(piece, x=12.6, y=-1.1, z=-80.84, ry=-90, rz=85)
    return s3d.group(name, piece)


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
