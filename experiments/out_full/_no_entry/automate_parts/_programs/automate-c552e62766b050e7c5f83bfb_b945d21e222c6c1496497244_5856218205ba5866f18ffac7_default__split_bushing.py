import math

import sand3d as s3d


def split_bushing_alone():
    b0 = split_bushing_body()
    return s3d.assembly("split_bushing_alone", b0)


def split_bushing_body():
    return s3d.group(
        "split_bushing_body",
        s3d.transform(split_bushing("split_bushing"), x=0, y=0, z=4.81, rx=0, ry=0, rz=0),
    )


def split_bushing(
    name, length=9.62, bore=3.35, body_d=4.75, flange_d=6, flange_h=0.77, lower_d=4.9, lower_h=1.83
):
    body = s3d.extrude(name, s3d.circle(body_d), length, both=True)
    s3d.hole(body, bore)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=-2.59)
    lower = s3d.at(s3d.extrude("lower", s3d.circle(lower_d), lower_h, both=True), z=-3.89)
    lip = s3d.at(s3d.extrude("lip", s3d.circle(5.15), 0.21, both=True), z=4.705)
    s3d.join(body, flange, lower, lip)
    s3d.hole(body, bore)
    split = s3d.extrude("split", s3d.rect(0.47, 8), 5.5)
    split = s3d.at(split, z=2.1)
    s3d.cut(body, split)
    return body
