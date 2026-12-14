import math

import sand3d as s3d


def pipe_alone():
    b0 = pipe_body()
    return s3d.assembly("pipe_alone", b0)


def pipe_body():
    return s3d.group(
        "pipe_body",
        s3d.transform(pipe("pipe"), x=0, y=0, z=10.51, rx=0, ry=0, rz=0),
    )


def pipe(
    name,
    length=60,
    outer=21,
    bore=15,
    slot_width=4.2,
    shoulder=4.8,
    relief_end=9,
    hole_x=9.6,
    bevel=0.5,
):
    body = s3d.extrude(name, s3d.circle(outer), length, both=True)
    s3d.hole(body, bore)
    s3d.chamfer(body, bevel, edges="top")
    body = s3d.at(body, ry=90)
    side_reliefs(body, length, outer, slot_width, shoulder, relief_end)
    s3d.hole(body, slot_width, on=s3d.Frame((hole_x, 0, outer / 2)), depth=outer)
    return body


def side_reliefs(body, length, outer, width, shoulder, end):
    radius = width / 2
    outline = s3d.poly(
        [
            (shoulder, outer),
            (end, outer),
            (end, radius),
            (length / 2 + 1, radius),
            (length / 2 + 1, -radius),
            (shoulder + radius, -radius),
            s3d.arc(center=(shoulder + radius, 0), r=radius, start=270, end=180),
            (shoulder, outer),
        ]
    )
    tool = s3d.extrude("side_relief", outline, outer)
    tool = s3d.at(tool, rx=90)
    twin = s3d.transform(s3d.copy(tool), rx=180)
    s3d.cut(body, tool, twin)
