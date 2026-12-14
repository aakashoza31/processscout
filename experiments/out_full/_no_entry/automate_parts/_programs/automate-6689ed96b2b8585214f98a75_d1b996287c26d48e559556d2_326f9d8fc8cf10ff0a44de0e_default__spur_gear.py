import math

import sand3d as s3d


def spur_gear_alone():
    b0 = spur_gear_body()
    return s3d.assembly("spur_gear_alone", b0)


def spur_gear_body():
    return s3d.group(
        "spur_gear_body",
        s3d.transform(spur_gear("spur_gear"), x=0, y=0, z=28.48, rx=0, ry=0, rz=0),
    )


def spur_gear(name, width=42, module=3, teeth=17, center_offset=0.15):
    raw = s3d.gear(name, teeth=teeth, module=module, width=width)
    centered = s3d.at(raw, z=-width / 2, rz=180)
    return s3d.transform(centered, x=center_offset, rx=90)
