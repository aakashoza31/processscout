import math

import sand3d as s3d


def slider_handle_alone():
    b0 = slider_handle_body()
    return s3d.assembly("slider_handle_alone", b0)


def slider_handle_body():
    return s3d.group(
        "slider_handle_body",
        s3d.transform(slider_handle("slider_handle"), x=0, y=0, z=11.43, rx=0, ry=0, rz=0),
    )


def slider_handle(name, width=12.7, depth=30.48, height=22.86, shaft_d=9.65, shaft_length=25.4):
    head_depth = depth - shaft_length
    head = s3d.at(
        s3d.extrude(name, s3d.rect(width, head_depth), height, both=True),
        y=(depth - head_depth) / 2,
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), rx=90, y=-2.54
    )
    return s3d.join(head, shaft)
