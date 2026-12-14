import math

import sand3d as s3d


def sliding_pivot_brick_alone():
    b0 = sliding_pivot_brick_body()
    return s3d.assembly("sliding_pivot_brick_alone", b0)


def sliding_pivot_brick_body():
    return s3d.group(
        "sliding_pivot_brick_body",
        s3d.transform(
            sliding_pivot_brick("sliding_pivot_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0
        ),
    )


def sliding_pivot_brick(name, w=15.6, d=15.6, h=11.4, stud_d=4.8, stud_h=1.8, pitch_r=5.52):
    base_h = h - stud_h
    base_z = -stud_h / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h, both=True), z=base_z)
    cavity_h = 8.2
    cavity_z = -1.6
    cavity = s3d.at(
        s3d.extrude("cavity", s3d.rect(w - 2.8, d - 2.8), cavity_h, both=True), z=cavity_z
    )
    s3d.cut(body, cavity)
    tube = s3d.at(s3d.extrude("tube", s3d.circle(6), cavity_h, both=True), z=cavity_z)
    s3d.join(body, tube)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(5), cavity_h, both=True), z=cavity_z)
    s3d.cut(body, bore)
    studs = s3d.at(s3d.extrude("stud", s3d.circle(stud_d), stud_h, both=True), z=4.8)
    studs = s3d.at(studs, on=s3d.ring(4, pitch_r, start=45))
    s3d.join(body, studs)
    small_bores = s3d.at(s3d.extrude("small_bore", s3d.circle(2.8), 0.9, both=True), z=2.95)
    small_bores = s3d.at(small_bores, on=s3d.ring(4, pitch_r, start=45))
    s3d.cut(body, small_bores)
    return body
