import math

import sand3d as s3d


def short_guide_tube_alone():
    b0 = short_guide_tube_body()
    return s3d.assembly("short_guide_tube_alone", b0)


def short_guide_tube_body():
    return s3d.group(
        "short_guide_tube_body",
        s3d.transform(short_guide_tube("short_guide_tube"), x=0, y=0, z=44, rx=0, ry=0, rz=0),
    )


def short_guide_tube(name, diameter=28, length=88, bore=20, bore_length=84):
    tube = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(tube, bore, depth=bore_length)
    return tube
