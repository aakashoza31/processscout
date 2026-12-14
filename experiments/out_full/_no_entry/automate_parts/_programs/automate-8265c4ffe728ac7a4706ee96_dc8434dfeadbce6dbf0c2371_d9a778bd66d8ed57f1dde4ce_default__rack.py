import math

import sand3d as s3d


def rack_alone():
    b0 = rack_body()
    return s3d.assembly("rack_alone", b0)


def rack_body():
    return s3d.group(
        "rack_body",
        s3d.transform(rack("rack"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def rack(name, length=100.54, thickness=4.5, height=15):
    pitch = length / 32
    tooth_h = height * 0.16
    base_h = height - tooth_h
    base = s3d.extrude(name, s3d.rect(length, thickness), base_h, both=True)
    base = s3d.at(base, z=-tooth_h / 2)
    tooth_profile = s3d.poly([(-pitch * 0.43, 0), (pitch * 0.43, 0), (0, tooth_h)])
    teeth = s3d.extrude("teeth", tooth_profile, thickness, both=True)
    teeth = s3d.at(teeth, on=s3d.grid(32, 1, pitch).move(y=0), z=base_h / 2 - tooth_h / 2)
    s3d.join(base, teeth)
    return base
