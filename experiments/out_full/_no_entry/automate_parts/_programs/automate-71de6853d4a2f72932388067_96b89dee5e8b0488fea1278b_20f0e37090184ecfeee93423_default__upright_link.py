import math

import sand3d as s3d


def upright_link_alone():
    b0 = upright_link_body()
    return s3d.assembly("upright_link_alone", b0)


def upright_link_body():
    return s3d.group(
        "upright_link_body",
        s3d.transform(upright_link("upright_link"), x=0, y=0, z=105, rx=0, ry=0, rz=0),
    )


def upright_link(name, w=6, d=20, h=210, bore_d=5, bore_z=94.27):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=w / 2), d, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(1, 0, 0)))
    return plate
