import math

import sand3d as s3d


def right_grooved_side_alone():
    b0 = right_grooved_side_body()
    return s3d.assembly("right_grooved_side_alone", b0)


def right_grooved_side_body():
    return s3d.group(
        "right_grooved_side_body",
        s3d.transform(
            right_grooved_side("right_grooved_side"), x=0, y=0, z=330.6, rx=0, ry=0, rz=0
        ),
    )


def right_grooved_side(name, thickness=11.91, width=304.8, height=661.19):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    groove = s3d.at(
        s3d.extrude("groove", s3d.rect(thickness / 2, width), thickness / 1), x=-thickness / 4
    )
    cuts = (
        s3d.at(s3d.copy(groove), z=-159.345),
        s3d.at(s3d.copy(groove), z=0),
        s3d.at(s3d.copy(groove), z=159.345),
    )
    return s3d.cut(plate, cuts)
