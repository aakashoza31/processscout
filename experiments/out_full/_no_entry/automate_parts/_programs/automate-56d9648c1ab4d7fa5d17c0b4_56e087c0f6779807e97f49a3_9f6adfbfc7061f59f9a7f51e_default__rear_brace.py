import math

import sand3d as s3d


def rear_brace_alone():
    b0 = rear_brace_body()
    return s3d.assembly("rear_brace_alone", b0)


def rear_brace_body():
    return s3d.group(
        "rear_brace_body",
        s3d.transform(rear_brace("rear_brace"), x=0, y=0, z=33.69, rx=0, ry=0, rz=0),
    )


def rear_brace(name, w=103.06, length=279.4, h=67.38, thickness=6.35, angle=21.5):
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    peak_x = -w / 4
    peak_z = h / 2
    end_z = peak_z - (w / 2 - peak_x) * math.tan(a)
    section = s3d.poly(
        [
            (-w / 2, -h / 2),
            (peak_x, peak_z),
            (w / 2, end_z),
            (w / 2 - thickness * s, end_z - thickness * c),
            (peak_x + thickness * (c - s), peak_z - thickness * (c + s)),
            (-w / 2 + thickness / c, -h / 2),
        ]
    )
    brace = s3d.extrude(name, section, length, both=True)
    return s3d.at(brace, rx=90)
