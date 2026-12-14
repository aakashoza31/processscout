import math

import sand3d as s3d


def pivot_fastener_alone():
    b0 = pivot_fastener_body()
    return s3d.assembly("pivot_fastener_alone", b0)


def pivot_fastener_body():
    return s3d.group(
        "pivot_fastener_body",
        s3d.transform(pivot_fastener("pivot_fastener"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def pivot_fastener(name, head_d=8, stem_d=6, bore_d=4, height=4):
    step_h = height / 2
    stem = s3d.extrude("stem", s3d.circle(stem_d), step_h, both=True)
    s3d.at(stem, z=-step_h / 2)
    s3d.hole(stem, bore_d, depth=step_h, on=stem.face("bottom"))
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), step_h, both=True), z=step_h / 2)
    s3d.join(stem, head)
    return stem
