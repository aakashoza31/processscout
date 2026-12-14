import math

import sand3d as s3d


def drive_shaft_alone():
    b0 = drive_shaft_body()
    return s3d.assembly("drive_shaft_alone", b0)


def drive_shaft_body():
    return s3d.group(
        "drive_shaft_body",
        s3d.transform(drive_shaft("drive_shaft"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def drive_shaft(
    name,
    bore=25,
    small_bore=13,
    body_d=33,
    flange_d=40,
    length=43,
    flange_t=7,
    recess_depth=10,
    nose_chamfer=1,
    bore_chamfer=0.5,
):
    end = length / 2
    shoulder = -end + flange_t
    shaft = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -end),
                (flange_d / 2, -end),
                (flange_d / 2, shoulder),
                (body_d / 2, shoulder),
                (body_d / 2, end - nose_chamfer),
                (body_d / 2 - nose_chamfer, end),
                (0, end),
            ]
        ),
    )
    shaft = s3d.at(shaft, rx=-90)
    return shaft_bores(shaft, small_bore, bore, length, recess_depth, bore_chamfer)


def shaft_bores(shaft, small_bore, bore, length, recess_depth, bore_chamfer):
    s3d.hole(shaft, small_bore, on=s3d.Frame((0, length / 2, 0), normal=(0, 1, 0)))
    s3d.hole(
        shaft,
        bore,
        on=s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0)),
        depth=recess_depth,
        csk=(bore + 2 * bore_chamfer, 90),
    )
    return shaft
