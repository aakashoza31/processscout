import math

import sand3d as s3d


def angle_bracket_alone():
    b0 = angle_bracket_body()
    return s3d.assembly("angle_bracket_alone", b0)


def angle_bracket_body():
    return s3d.group(
        "angle_bracket_body",
        s3d.transform(angle_bracket("angle_bracket"), x=0, y=0, z=250, rx=0, ry=0, rz=0),
    )


def angle_bracket(name, w=512.5, d=512.5, h=500, t=25, bore=100, depth=25):
    plate_x = s3d.at(s3d.extrude("plate_x", s3d.rect(t, d), h), x=w / 2 - t / 2, z=-h / 2)
    plate_y = s3d.at(s3d.extrude("plate_y", s3d.rect(w, t), h), y=-d / 2 + t / 2, z=-h / 2)
    bracket = s3d.join(plate_x, plate_y)
    s3d.hole(bracket, bore, depth=depth, on=s3d.local(bracket, x=-6.25, y=-243.75, z=0, rx=90))
    s3d.hole(bracket, bore, depth=depth, on=s3d.local(bracket, x=243.75, y=6.25, z=0, ry=90))
    return bracket
