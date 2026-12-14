import math

import sand3d as s3d


def sliding_bracket_alone():
    b0 = sliding_bracket_body()
    return s3d.assembly("sliding_bracket_alone", b0)


def sliding_bracket_body():
    return s3d.group(
        "sliding_bracket_body",
        s3d.transform(sliding_bracket("sliding_bracket"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def sliding_bracket(
    name, w=19, d=15.51, t=3, arm=10, bore_d=7.4, bore_y=1.74, recess=7.5, bevel=0.75
):
    upright = s3d.extrude(name, s3d.rect(arm, d), t, both=True)
    crossbar = s3d.at(s3d.extrude("crossbar", s3d.rect(w, arm), t, both=True), y=bore_y)
    plate = s3d.join(upright, crossbar)
    return recess_and_bore(plate, bore_d, bore_y, t, recess, bevel)


def recess_and_bore(plate, diameter, y, thickness, width, bevel):
    s3d.hole(plate, diameter, on=(0, y))
    frame = s3d.Frame((0, y, thickness / 2)).turn(rz=45)
    s3d.pocket(plate, s3d.rect(width, width), depth=thickness - 1, on=frame)
    s3d.chamfer(plate, bevel, edges="cut")
    return plate
