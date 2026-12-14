import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=137.5, rx=0, ry=0, rz=0),
    )


def crank_handle(name, w=50, d=25, h=275, bore_d=10, head_len=25):
    stem_h = h - d
    stem = s3d.at(s3d.extrude(name, s3d.rect(d, d), stem_h, both=True), z=-d / 2)
    axial = s3d.at(s3d.extrude("axial bore", s3d.circle(bore_d), 140, both=True), z=-67.5)
    point = s3d.at(s3d.cone("drill point", bore_d, bore_d / 2), z=4)
    s3d.cut(stem, axial, point)
    head = s3d.at(s3d.extrude("head", s3d.circle(w), head_len, both=True), rx=90, z=112.5)
    s3d.hole(head, bore_d, on=s3d.local(head, y=head_len / 2, rx=90))
    s3d.cut(
        head,
        s3d.at(s3d.extrude("head bore", s3d.circle(bore_d), head_len, both=True), rx=90, z=112.5),
    )
    s3d.join(stem, head)
    return stem
