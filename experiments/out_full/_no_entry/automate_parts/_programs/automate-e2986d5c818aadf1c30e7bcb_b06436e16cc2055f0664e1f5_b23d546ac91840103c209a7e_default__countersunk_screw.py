import math

import sand3d as s3d


def countersunk_screw_alone():
    b0 = countersunk_screw_body()
    return s3d.assembly("countersunk_screw_alone", b0)


def countersunk_screw_body():
    return s3d.group(
        "countersunk_screw_body",
        s3d.transform(countersunk_screw("countersunk_screw"), x=0, y=0, z=10.15, rx=0, ry=0, rz=0),
    )


def countersunk_screw(
    name,
    length=20.3,
    shank_d=3.92,
    head_d=11.2,
    thread_d=5,
    pitch=0.8,
    rim=0.31,
    socket_d=4.6,
    socket_depth=2.3,
    pin_d=1.14,
    scallop_d=3.1,
    scallop_radius=3.26,
):
    top = length / 2
    bottom = top - (length - rim)
    shoulder = top - rim - (head_d - thread_d) / 2
    shaft = s3d.at(s3d.thread(name, thread_d, shoulder - bottom, pitch), z=bottom)
    core = s3d.at(s3d.cylinder("core", shank_d, shoulder - bottom), z=bottom)
    head = s3d.revolve(
        "head",
        s3d.poly(
            [
                (0, shoulder),
                (thread_d / 2, shoulder),
                (head_d / 2, top - rim),
                (head_d / 2, top),
                (0, top),
            ]
        ),
    )
    screw = s3d.join(shaft, core, head)
    return drive_socket(screw, socket_d, socket_depth, pin_d, top, scallop_d, scallop_radius)


def drive_socket(ob, diameter, depth, pin_d, top, scallop_d, scallop_radius):
    tool = s3d.at(s3d.cylinder("socket", diameter, depth), z=top - depth)
    tool = s3d.hole(tool, scallop_d, on=s3d.ring(6, scallop_radius))
    ob = s3d.cut(ob, tool)
    pin = s3d.at(s3d.cylinder("pin", pin_d, depth), z=top - depth)
    return s3d.join(ob, pin)
