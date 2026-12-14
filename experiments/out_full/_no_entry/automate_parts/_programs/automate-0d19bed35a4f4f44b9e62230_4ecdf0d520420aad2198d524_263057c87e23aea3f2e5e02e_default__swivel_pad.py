import math

import sand3d as s3d


def swivel_pad_alone():
    b0 = swivel_pad_body()
    return s3d.assembly("swivel_pad_alone", b0)


def swivel_pad_body():
    return s3d.group(
        "swivel_pad_body",
        s3d.transform(swivel_pad("swivel_pad"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def swivel_pad(name, flange_d=10, flange_h=1, stem_d=4, stem_h=4, bore_d=3, bore_h=2):
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_h), z=-stem_h / 2 - flange_h / 2)
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=stem_h / 2 - flange_h / 2)
    pad = s3d.join(stem, flange)
    s3d.hole(
        pad,
        bore_d,
        depth=bore_h,
        on=s3d.Frame((0, 0, -stem_h / 2 - flange_h / 2), normal=(0, 0, -1)),
    )
    return pad
