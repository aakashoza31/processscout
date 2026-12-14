import math

import sand3d as s3d


def battery_alone():
    b0 = battery_body()
    return s3d.assembly("battery_alone", b0)


def battery_body():
    return s3d.group(
        "battery_body",
        s3d.transform(battery("battery"), x=0, y=0, z=2.55, rx=0, ry=0, rz=0),
    )


def battery(name, width=11, depth=20.5, height=5.1, ledge=4, base_height=1.5, rotation=15):
    base = s3d.extrude(name, s3d.rect(width, depth), base_height, both=True)
    base = s3d.transform(base, z=(base_height - height) / 2)
    upper = s3d.extrude("upper", s3d.rect(width, depth - ledge), height - base_height, both=True)
    upper = s3d.transform(upper, y=-ledge / 2, z=base_height / 2)
    return s3d.transform(s3d.join(base, upper), rz=rotation)
