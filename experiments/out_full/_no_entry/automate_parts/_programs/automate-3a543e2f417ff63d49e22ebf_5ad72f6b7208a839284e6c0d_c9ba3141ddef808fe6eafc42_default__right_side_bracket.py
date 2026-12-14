import math

import sand3d as s3d


def right_side_bracket_alone():
    b0 = right_side_bracket_body()
    return s3d.assembly("right_side_bracket_alone", b0)


def right_side_bracket_body():
    return s3d.group(
        "right_side_bracket_body",
        s3d.transform(right_side_bracket("right_side_bracket"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def right_side_bracket(name, width=25.4, depth=25.4, height=19.05):
    wall = width / 5
    leg_a = s3d.at(
        s3d.extrude("upright", s3d.rect(wall, depth), height, both=True),
        x=-width / 2 + wall / 2,
        y=0.5868,
    )
    leg_b = s3d.at(
        s3d.extrude("foot", s3d.rect(width - wall, wall), height, both=True), x=wall / 2, y=-9.57
    )
    body = s3d.join(leg_a, leg_b)
    bore_frame = s3d.Frame((2.54, -9.57, -1.24), normal=(0, -0.98, 0.17))
    s3d.hole(body, 6.76, depth=6.35, on=bore_frame)
    return body
