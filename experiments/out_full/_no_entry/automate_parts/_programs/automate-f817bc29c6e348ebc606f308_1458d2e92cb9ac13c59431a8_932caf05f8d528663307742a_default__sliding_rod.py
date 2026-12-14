import math

import sand3d as s3d


def sliding_rod_alone():
    b0 = sliding_rod_body()
    return s3d.assembly("sliding_rod_alone", b0)


def sliding_rod_body():
    return s3d.group(
        "sliding_rod_body",
        s3d.transform(sliding_rod("sliding_rod"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def sliding_rod(name, w=25.4, length=304.8):
    neck = w * 0.75
    head_len = w
    shaft_len = length - head_len
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.rect(neck, neck), shaft_len, both=True), rx=90, y=-head_len / 2
    )
    head = s3d.at(
        s3d.extrude("head", s3d.rect(w, w), head_len, both=True), rx=90, y=length / 2 - head_len / 2
    )
    return s3d.join(shaft, head)
