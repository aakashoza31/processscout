import math

import sand3d as s3d


def left_grooved_side_alone():
    b0 = left_grooved_side_body()
    return s3d.assembly("left_grooved_side_alone", b0)


def left_grooved_side_body():
    return s3d.group(
        "left_grooved_side_body",
        s3d.transform(left_grooved_side("left_grooved_side"), x=0, y=0, z=330.6, rx=0, ry=0, rz=0),
    )


def left_grooved_side(name, thickness=11.91, width=304.8, height=661.19):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    groove_width = height / 55.5
    groove_depth = thickness * 5.55 / 11.91
    grooves = s3d.at(
        s3d.box("groove", groove_depth, width, groove_width),
        x=-thickness / 2 + groove_depth / 2,
        z=0,
    )
    grooves = s3d.at(s3d.copy(grooves), on=s3d.grid(1, 1).move(z=-height / 4))
    s3d.cut(plate, grooves)
    return plate
