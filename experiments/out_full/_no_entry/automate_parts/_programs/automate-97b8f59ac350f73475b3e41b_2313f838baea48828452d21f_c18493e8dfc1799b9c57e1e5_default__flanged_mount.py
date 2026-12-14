import math

import sand3d as s3d


def flanged_mount_alone():
    b0 = flanged_mount_body()
    return s3d.assembly("flanged_mount_alone", b0)


def flanged_mount_body():
    return s3d.group(
        "flanged_mount_body",
        s3d.transform(flanged_mount("flanged_mount"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def flanged_mount(
    name,
    flange_d=76.2,
    flange_t=12.7,
    tube_d=38.1,
    tube_h=50.8,
    bore_d=25.4,
    bolt_d=6.76,
    bolt_r=28.74,
    side_d=5.11,
):
    bottom = -(flange_t + tube_h) / 2
    shoulder = bottom + flange_t
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), flange_t), z=bottom)
    tube = s3d.at(s3d.extrude("tube", s3d.circle(tube_d), tube_h), z=shoulder)
    body = s3d.join(flange, tube)
    bore(body, bore_d, tube_h)
    mounting_holes(body, bolt_d, bolt_r, flange_t, bottom)
    radial_hole(body, side_d, tube_d, bore_d, (flange_t + tube_h) / 2 - flange_t)
    return body


def bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))


def mounting_holes(body, diameter, radius, depth, bottom):
    return s3d.hole(
        body, diameter, depth=depth, on=s3d.ring(4, radius, start=45).move(z=bottom + depth)
    )


def radial_hole(body, diameter, outer_d, inner_d, height):
    return s3d.hole(
        body,
        diameter,
        depth=(outer_d - inner_d) / 2 + diameter,
        on=s3d.Frame((0, outer_d / 2, height), normal=(0, 1, 0)),
    )
