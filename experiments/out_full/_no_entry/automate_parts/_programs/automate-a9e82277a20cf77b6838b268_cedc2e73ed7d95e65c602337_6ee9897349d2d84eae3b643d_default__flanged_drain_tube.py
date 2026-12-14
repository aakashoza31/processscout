import math

import sand3d as s3d


def flanged_drain_tube_alone():
    b0 = flanged_drain_tube_body()
    return s3d.assembly("flanged_drain_tube_alone", b0)


def flanged_drain_tube_body():
    return s3d.group(
        "flanged_drain_tube_body",
        s3d.transform(
            flanged_drain_tube("flanged_drain_tube"), x=0, y=0, z=76.83, rx=0, ry=0, rz=0
        ),
    )


def flanged_drain_tube(
    name,
    body_d=31.75,
    body_l=91.88,
    mid_d=33.6,
    mid_l=37.17,
    upper_d=34.16,
    upper_l=21.31,
    flange_d=52.58,
):
    body = s3d.at(s3d.extrude("barrel", s3d.circle(body_d), body_l + 1, both=True), z=-30.89)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_l + 1, both=True), z=34.12)
    upper = s3d.at(s3d.extrude("upper", s3d.circle(upper_d), upper_l + 1, both=True), z=63.64)
    lip = s3d.at(s3d.cone("lip", flange_d, 0.81, d2=upper_d), z=75.78)
    part = s3d.join(body, middle, upper, lip)
    s3d.hole(part, 30.86)
    return part
