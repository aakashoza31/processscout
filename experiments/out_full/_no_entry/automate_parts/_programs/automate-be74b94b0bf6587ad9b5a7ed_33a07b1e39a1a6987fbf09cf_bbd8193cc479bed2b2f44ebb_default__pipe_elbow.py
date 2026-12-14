import math

import sand3d as s3d


def pipe_elbow_alone():
    b0 = pipe_elbow_body()
    return s3d.assembly("pipe_elbow_alone", b0)


def pipe_elbow_body():
    return s3d.group(
        "pipe_elbow_body",
        s3d.transform(pipe_elbow("pipe_elbow"), x=0, y=0, z=43.83, rx=0, ry=0, rz=0),
    )


def pipe_elbow(name, bend_d=102, outer_r=30, inner_r=26.09, end_offset=43.83):
    bend = curved_tube(name, bend_d / 2, outer_r, inner_r)
    return s3d.at(bend, rx=90, rz=180, x=end_offset, z=-end_offset)


def curved_tube(name, radius, outer_r, inner_r):
    section = s3d.poly(
        [
            (radius + outer_r, 0),
            s3d.arc(center=(radius, 0), r=outer_r, start=0, end=360),
            (radius + inner_r, 0),
            s3d.arc(center=(radius, 0), r=inner_r, start=360, end=0),
        ]
    )
    return s3d.revolve(name, section, angle=90)
