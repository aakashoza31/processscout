import math

import sand3d as s3d


def end_plunger_alone():
    b0 = end_plunger_body()
    return s3d.assembly("end_plunger_alone", b0)


def end_plunger_body():
    return s3d.group(
        "end_plunger_body",
        s3d.transform(end_plunger("end_plunger"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def end_plunger(
    name,
    head_d=4,
    length=6.3,
    head_l=3.49,
    thread_d=2.98,
    root_d=2.33,
    pitch=0.5,
    runout_d=3.09,
    edge_t=0.01,
):
    shoulder = length / 2 - head_l
    head = s3d.at(s3d.extrude(name, s3d.circle(head_d), head_l), rx=-90, y=shoulder)
    stem = threaded_stem(thread_d, length - head_l, pitch, root_d, runout_d, edge_t)
    stem = s3d.at(stem, rx=-90, y=-length / 2)
    return s3d.join(head, stem)


def threaded_stem(d, length, pitch, root_d, runout_d, edge_t):
    stem = s3d.wire("thread_crest", s3d.helix(d, pitch, length), edge_t)
    root = s3d.cylinder("root", root_d, length)
    runout_l = (runout_d - root_d) / 2
    runout = s3d.at(s3d.cone("runout", root_d, runout_l, d2=runout_d), z=length - runout_l)
    return s3d.join(root, stem, runout)
