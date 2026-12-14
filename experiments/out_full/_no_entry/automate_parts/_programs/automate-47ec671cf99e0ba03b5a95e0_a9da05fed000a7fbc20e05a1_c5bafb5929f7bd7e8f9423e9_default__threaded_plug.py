import math

import sand3d as s3d


def threaded_plug_alone():
    b0 = threaded_plug_body()
    return s3d.assembly("threaded_plug_alone", b0)


def threaded_plug_body():
    return s3d.group(
        "threaded_plug_body",
        s3d.transform(threaded_plug("threaded_plug"), x=0, y=0, z=9.44, rx=0, ry=0, rz=0),
    )


def threaded_plug(name, shank_d=28.5, shank_l=13, head_d=36, head_l=3, pitch=5, ridge_d=2):
    axis_z = -0.42
    low = axis_z - shank_l / 2
    shank = s3d.at(s3d.extrude(name, s3d.circle(shank_d), shank_l, both=True), z=axis_z)
    head = s3d.at(s3d.cylinder("head", head_d, head_l), z=low + shank_l)
    ridge = thread_ridges(shank_d, shank_l, pitch, ridge_d, low)
    return s3d.join(shank, head, ridge)


def thread_ridges(d, length, pitch, ridge_d, low):
    ridge = s3d.wire("thread", s3d.helix(d, pitch, length + 2 * pitch), ridge_d)
    ridge = s3d.at(ridge, z=low - pitch, rz=180)
    limit = s3d.at(s3d.cylinder("trim", d + 2 * ridge_d, length), z=low)
    return s3d.intersect(ridge, limit)
