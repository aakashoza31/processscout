import math

import sand3d as s3d


def sliding_bolt_alone():
    b0 = sliding_bolt_body()
    return s3d.assembly("sliding_bolt_alone", b0)


def sliding_bolt_body():
    return s3d.group(
        "sliding_bolt_body",
        s3d.transform(sliding_bolt("sliding_bolt"), x=0, y=0, z=9.16, rx=0, ry=0, rz=0),
    )


def sliding_bolt(
    name,
    w=4.553,
    d=3,
    length=18.32,
    bore_d=2,
    cross_d=12.85,
    cross_z=-15.17,
    side_x=0.97,
    side_y=0.26,
    side_z=0.04,
):
    bolt = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    intercept = w / 2 - side_y / side_x * d / 2 - side_z / side_x * length / 2
    bolt = trim_sides(bolt, intercept, side_x, side_y, side_z)
    bolt = s3d.hole(bolt, bore_d, on=s3d.Frame((0, d / 2, length / 2)), depth=length)
    bolt = s3d.hole(bolt, cross_d, on=s3d.Frame((0, d / 2, cross_z), normal=(0, 1, 0)), depth=d)
    return bolt


def trim_sides(ob, intercept, nx, ny, nz):
    ob = s3d.split(ob, s3d.Frame((intercept, 0, 0), normal=(-nx, ny, -nz)), keep="above")
    ob = s3d.split(ob, s3d.Frame((-intercept, 0, 0), normal=(nx, ny, -nz)), keep="above")
    return ob
