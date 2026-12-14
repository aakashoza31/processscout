import math

import sand3d as s3d


def bearing_retainer_alone():
    b0 = bearing_retainer_body()
    return s3d.assembly("bearing_retainer_alone", b0)


def bearing_retainer_body():
    return s3d.group(
        "bearing_retainer_body",
        s3d.transform(bearing_retainer("bearing_retainer"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def bearing_retainer(name, outer_d=30, height=6, bore_d=22, counterbore_d=24, step_h=1):
    part = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    s3d.hole(part, bore_d)
    s3d.hole(part, counterbore_d, on=s3d.Frame((0, 0, height / 2)), depth=height - step_h)
    return part
