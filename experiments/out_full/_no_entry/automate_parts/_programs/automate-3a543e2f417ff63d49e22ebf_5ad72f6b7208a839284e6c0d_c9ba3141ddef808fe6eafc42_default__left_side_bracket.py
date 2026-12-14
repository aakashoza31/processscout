import math

import sand3d as s3d


def left_side_bracket_alone():
    b0 = left_side_bracket_body()
    return s3d.assembly("left_side_bracket_alone", b0)


def left_side_bracket_body():
    return s3d.group(
        "left_side_bracket_body",
        s3d.transform(left_side_bracket("left_side_bracket"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def left_side_bracket(name, w=25.4, d=25.4, h=19.05, bore_d=6.76):
    leg = 5.08
    y_center = 0.5868
    foot_y = -9.57
    upright = s3d.at(
        s3d.extrude("upright", s3d.rect(leg, d), h, both=True), x=w / 2 - leg / 2, y=y_center
    )
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w, leg), h, both=True), y=foot_y)
    bracket = s3d.join(upright, foot)
    bore_frame = s3d.Frame((-2.54, -9.57, -1.24), normal=(0, -0.98, 0.17))
    s3d.hole(bracket, bore_d, on=bore_frame, depth=6.35)
    return bracket
