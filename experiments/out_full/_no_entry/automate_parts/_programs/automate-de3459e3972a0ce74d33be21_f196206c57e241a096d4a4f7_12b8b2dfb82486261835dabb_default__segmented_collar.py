import math

import sand3d as s3d


def segmented_collar_alone():
    b0 = segmented_collar_body()
    return s3d.assembly("segmented_collar_alone", b0)


def segmented_collar_body():
    return s3d.group(
        "segmented_collar_body",
        s3d.transform(segmented_collar("segmented_collar"), x=0, y=0, z=1.45, rx=0, ry=0, rz=0),
    )


def segmented_collar(
    name,
    outer_d=20.5,
    inner_d=10.5,
    shoulder_d=19.15,
    hub_d=11.85,
    height=2.9,
    shoulder_h=2.41,
    shoulder_z=0.24,
):
    outer = s3d.extrude(name + "_outer", s3d.circle(outer_d), height, both=True)
    outer = s3d.hole(outer, shoulder_d, depth=shoulder_h, on=outer.face("top"))
    inner = s3d.extrude(name + "_inner", s3d.circle(hub_d), shoulder_h, both=True)
    inner = s3d.at(inner, z=shoulder_z)
    collar = s3d.join(outer, inner)
    return s3d.hole(collar, inner_d)
