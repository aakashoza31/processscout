import math

import sand3d as s3d


def striking_bar_alone():
    b0 = striking_bar_body()
    return s3d.assembly("striking_bar_alone", b0)


def striking_bar_body():
    return s3d.group(
        "striking_bar_body",
        s3d.transform(striking_bar("striking_bar"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def striking_bar(name, w=37, d=42, t=2):
    side_y = s3d.at(s3d.extrude("side_y", s3d.circle(t), d - t, both=True), rx=90, x=(w - t) / 2)
    other_y = s3d.transform(s3d.copy(side_y), mirror="x")
    side_x = s3d.at(s3d.extrude("side_x", s3d.circle(t), w - t, both=True), ry=90, y=(d - t) / 2)
    other_x = s3d.transform(s3d.copy(side_x), mirror="y")
    return s3d.join(side_y, other_y, side_x, other_x)
