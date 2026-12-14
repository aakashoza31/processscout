import math

import sand3d as s3d


def drilled_base_slat_alone():
    b0 = drilled_base_slat_body()
    return s3d.assembly("drilled_base_slat_alone", b0)


def drilled_base_slat_body():
    return s3d.group(
        "drilled_base_slat_body",
        s3d.transform(drilled_base_slat("drilled_base_slat"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def drilled_base_slat(name, length=1200, width=140, thickness=45, bore_d=9):
    slat = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    drill_frames = [
        s3d.Frame((-length / 2 + 50, 0, 0), normal=(0, 1, 0)),
        s3d.Frame((0, 0, 0), normal=(0, 1, 0)),
        s3d.Frame((length / 2 - 50, 0, 0), normal=(0, 1, 0)),
    ]
    s3d.hole(slat, bore_d, depth=width, on=drill_frames)
    return slat
