import math

import sand3d as s3d


def pivot_bolt_alone():
    b0 = pivot_bolt_body()
    return s3d.assembly("pivot_bolt_alone", b0)


def pivot_bolt_body():
    return s3d.group(
        "pivot_bolt_body",
        s3d.transform(pivot_bolt("pivot_bolt"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def pivot_bolt(name, shaft_d=20, shaft_l=30, head_d=34.64, head_t=10, key_tip=11.8, key_w=5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-head_t / 2)
    head = s3d.at(
        s3d.extrude("head", s3d.polygon(6, head_d), head_t, both=True), rx=90, y=shaft_l / 2
    )
    key = integral_key(key_tip, key_w, head_t)
    return s3d.join(shaft, head, key)


def integral_key(reach, width, length):
    return s3d.at(
        s3d.extrude("key", s3d.rect(reach, length), width, both=True), x=reach / 2, y=length / 2
    )
