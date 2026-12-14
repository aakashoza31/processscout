import math

import sand3d as s3d


def pipe_support_alone():
    b0 = pipe_support_body()
    return s3d.assembly("pipe_support_alone", b0)


def pipe_support_body():
    return s3d.group(
        "pipe_support_body",
        s3d.transform(pipe_support("pipe_support"), x=0, y=0, z=72.5, rx=0, ry=0, rz=0),
    )


def pipe_support(name, width=260, thick=20, height=145, bore=54):
    half = width / 2
    bottom = -height / 2
    top = height / 2
    foot_top = bottom + thick
    seat_z = top - 10
    profile = s3d.poly(
        [
            (-half, bottom),
            (-half, foot_top),
            (-103, foot_top),
            (-42, top),
            (-27, top),
            s3d.arc((0, seat_z), bore / 2, 157, 383),
            (27, top),
            (42, top),
            (103, foot_top),
            (half, foot_top),
            (half, bottom),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, thick, both=True), rx=90)
    window = s3d.at(
        s3d.extrude(
            "window",
            s3d.poly([(-63, foot_top), (63, foot_top), (40, 5.5), (-40, 5.5)]),
            thick + 2,
            both=True,
        ),
        rx=90,
    )
    s3d.cut(part, window)
    return part
