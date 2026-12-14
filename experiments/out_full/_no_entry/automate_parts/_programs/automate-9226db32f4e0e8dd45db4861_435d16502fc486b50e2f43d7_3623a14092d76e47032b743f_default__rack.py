import math

import sand3d as s3d


def rack_alone():
    b0 = rack_body()
    return s3d.assembly("rack_alone", b0)


def rack_body():
    return s3d.group(
        "rack_body",
        s3d.transform(rack("rack"), x=0, y=0, z=98.42, rx=0, ry=0, rz=0),
    )


def rack(name, width=25.4, depth=19.05, length=196.85):
    body = s3d.extrude(name, s3d.rect(width, depth), length, both=True)
    tooth_pitch = length / 38
    tooth_height = tooth_pitch * 0.4
    tooth_depth = width * 0.08
    frames = s3d.grid(1, 31, 0, tooth_pitch, on=s3d.local(body, rx=90))
    tooth = s3d.at(
        s3d.extrude("rack_tooth", s3d.rect(tooth_depth, depth), tooth_height, both=True),
        x=width / 2 - tooth_depth / 2,
        rx=-90,
        on=frames,
    )
    s3d.join(body, tooth)
    return body
