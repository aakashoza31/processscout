import math

import sand3d as s3d


def control_knob_alone():
    b0 = control_knob_body()
    return s3d.assembly("control_knob_alone", b0)


def control_knob_body():
    return s3d.group(
        "control_knob_body",
        s3d.transform(control_knob("control_knob"), x=0, y=0, z=16.36, rx=0, ry=0, rz=0),
    )


def control_knob(name, diameter=30.48, length=12.81, button_d=6.35):
    body = s3d.at(s3d.cone("body", diameter, length, d2=diameter - 0.26), y=length / 2, rx=90)
    dimple = s3d.at(s3d.sphere("dimple", button_d), x=9.53, y=8.54, z=0)
    s3d.cut(body, dimple)
    return body
