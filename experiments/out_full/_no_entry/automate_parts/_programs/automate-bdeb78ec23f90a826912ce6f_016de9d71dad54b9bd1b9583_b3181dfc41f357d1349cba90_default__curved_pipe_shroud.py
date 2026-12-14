import math

import sand3d as s3d


def curved_pipe_shroud_alone():
    b0 = curved_pipe_shroud_body()
    return s3d.assembly("curved_pipe_shroud_alone", b0)


def curved_pipe_shroud_body():
    return s3d.group(
        "curved_pipe_shroud_body",
        s3d.transform(
            curved_pipe_shroud("curved_pipe_shroud"), x=0, y=0, z=86.48, rx=0, ry=0, rz=0
        ),
    )


def curved_pipe_shroud(name, diameter=88.9, bore=77.27, length=172.97, ridge_offset=25.4):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(body, bore)
    return miter_roof(body, length / 2, ridge_offset)


def miter_roof(body, height, offset):
    ridge = (offset, 0, height)
    body = s3d.split(body, s3d.Frame(ridge, normal=(-1, 0, 1)), keep="below")
    body = s3d.split(body, s3d.Frame(ridge, normal=(1, 0, 1)), keep="below")
    return body
