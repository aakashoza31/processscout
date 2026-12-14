import math

import sand3d as s3d


def pipe_saddle_alone():
    b0 = pipe_saddle_body()
    return s3d.assembly("pipe_saddle_alone", b0)


def pipe_saddle_body():
    return s3d.group(
        "pipe_saddle_body",
        s3d.transform(pipe_saddle("pipe_saddle"), x=0, y=0, z=4.03, rx=0, ry=0, rz=0),
    )


def pipe_saddle(name, length=22, width=8, height=8.05, mount_d=3, cradle_d=10.1):
    body = s3d.extrude(name, s3d.rect(length, width, r=3), height, both=True)
    cradle = s3d.at(
        s3d.cylinder("cradle_tool", cradle_d, width), rx=90, y=width / 2, z=height / 2 + 1.005
    )
    body = s3d.cut(body, cradle)
    s3d.hole(body, mount_d, on=s3d.grid(2, 1, length - 7))
    return body
