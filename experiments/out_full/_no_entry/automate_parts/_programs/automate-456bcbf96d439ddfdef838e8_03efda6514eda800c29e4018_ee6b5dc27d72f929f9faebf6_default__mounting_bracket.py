import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=32, t=4, h=24):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    s3d.hole(plate, 15.05, on=[(-4, 7)])
    s3d.hole(plate, 4, on=[(-4, -3.73), (-4, -8.93)])
    return s3d.at(plate, rx=90)
