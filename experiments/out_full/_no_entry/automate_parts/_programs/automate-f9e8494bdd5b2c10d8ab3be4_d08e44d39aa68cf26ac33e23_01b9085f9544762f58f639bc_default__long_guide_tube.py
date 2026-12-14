import math

import sand3d as s3d


def long_guide_tube_alone():
    b0 = long_guide_tube_body()
    return s3d.assembly("long_guide_tube_alone", b0)


def long_guide_tube_body():
    return s3d.group(
        "long_guide_tube_body",
        s3d.transform(long_guide_tube("long_guide_tube"), x=0, y=0, z=46, rx=0, ry=0, rz=0),
    )


def long_guide_tube(name, d=28, length=92, bore_d=20, bore_length=88):
    tube = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(tube, bore_d, depth=bore_length, on=s3d.local(tube, z=2))
    return tube
