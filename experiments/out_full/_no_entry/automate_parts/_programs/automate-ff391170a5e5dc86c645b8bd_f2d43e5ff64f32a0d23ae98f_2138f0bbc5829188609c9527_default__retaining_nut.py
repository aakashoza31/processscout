import math

import sand3d as s3d


def retaining_nut_alone():
    b0 = retaining_nut_body()
    return s3d.assembly("retaining_nut_alone", b0)


def retaining_nut_body():
    return s3d.group(
        "retaining_nut_body",
        s3d.transform(retaining_nut("retaining_nut"), x=0, y=0, z=65.64, rx=0, ry=0, rz=0),
    )


def retaining_nut(
    name,
    outer_d=127.6,
    width=30,
    bore_d=105,
    lip_d=93.9,
    lip_t=4.2,
    chamfer=5,
    notch_w=10,
    notch_depth=5,
    pitch=6,
    thread_depth=4.5,
    axis_y=1.19,
):
    r = outer_d / 2
    ri = bore_d / 2
    lo = axis_y - width / 2
    hi = axis_y + width / 2
    shoulder = hi - lip_t
    profile = [
        (ri + chamfer - 1, lo),
        (r - chamfer, lo),
        (r, lo + chamfer),
        (r, hi - chamfer),
        (r - chamfer, hi),
        (lip_d / 2, hi),
        (lip_d / 2, shoulder),
        (ri, shoulder),
        (ri, shoulder - pitch / 2),
        (ri + thread_depth, shoulder - pitch),
        (ri, shoulder - pitch * 1.5),
        (ri + thread_depth, shoulder - pitch * 2),
        (ri, shoulder - pitch * 2.5),
        (ri + thread_depth, shoulder - pitch * 3),
        (ri, shoulder - pitch * 3.5),
    ]
    body = s3d.at(s3d.revolve(name, profile), rx=-90)
    wrench_slots(body, r, notch_w, notch_depth, width, axis_y)
    return body


def wrench_slots(body, r, width, depth, length, center):
    tool = s3d.extrude("wrench_slot", s3d.rect(depth * 2, width), length + depth, both=True)
    frames = s3d.ring(6, r, start=90, on=s3d.Frame((0, center, 0), normal=(0, 1, 0)))
    s3d.cut(body, s3d.at(tool, on=frames))
