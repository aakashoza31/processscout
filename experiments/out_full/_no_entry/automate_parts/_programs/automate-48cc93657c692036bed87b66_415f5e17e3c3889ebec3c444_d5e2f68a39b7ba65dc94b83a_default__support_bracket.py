import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=100.15, rx=0, ry=0, rz=0),
    )


def support_bracket(name, width=132, thickness=2.5, height=200.3, inner_width=78, top=25.3):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    opening_height = height - top
    opening = s3d.extrude(
        "opening", s3d.rect(inner_width, opening_height + 2), thickness + 2, both=True
    )
    opening = s3d.at(opening, z=-(height - opening_height) / 2, rx=90)
    plate = s3d.at(plate, rx=90)
    return s3d.cut(plate, opening)
