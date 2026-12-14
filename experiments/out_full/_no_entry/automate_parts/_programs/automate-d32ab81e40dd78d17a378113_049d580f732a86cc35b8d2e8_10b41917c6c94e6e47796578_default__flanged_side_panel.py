import math

import sand3d as s3d


def flanged_side_panel_alone():
    b0 = flanged_side_panel_body()
    return s3d.assembly("flanged_side_panel_alone", b0)


def flanged_side_panel_body():
    return s3d.group(
        "flanged_side_panel_body",
        s3d.transform(flanged_side_panel("flanged_side_panel"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def flanged_side_panel(name, length=914.4, width=203.2, thickness=12.7):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    relief_w = width * 0.17
    end_w = length * 0.08
    notch = s3d.extrude("end_relief", s3d.rect(end_w, relief_w), thickness / 2, both=True)
    left = s3d.at(
        s3d.copy(notch), x=-length / 2 + end_w / 2, y=-width / 2 + relief_w / 2, z=-thickness / 4
    )
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.cut(plate, left, right)
    groove_w = thickness / 6
    groove = s3d.extrude("long_groove", s3d.rect(length, groove_w), thickness / 8)
    groove = s3d.at(groove, x=0, y=-width / 2 + width * 0.47, z=thickness / 2 - thickness / 16)
    s3d.cut(plate, groove)
    cross = s3d.extrude("cross_groove", s3d.rect(end_w * 0.65, width * 0.19), thickness / 10)
    cross_a = s3d.at(
        s3d.copy(cross),
        x=-length / 2 + end_w * 0.8,
        y=-width / 2 + width * 0.47,
        z=thickness / 2 - thickness / 20,
    )
    cross_b = s3d.transform(s3d.copy(cross_a), mirror="x")
    s3d.cut(plate, cross_a, cross_b)
    return plate
