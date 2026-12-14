import math

import sand3d as s3d


def ratchet_wheel_alone():
    b0 = ratchet_wheel_body()
    return s3d.assembly("ratchet_wheel_alone", b0)


def ratchet_wheel_body():
    return s3d.group(
        "ratchet_wheel_body",
        s3d.transform(ratchet_wheel("ratchet_wheel"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def ratchet_wheel(name, d=60, t=3, teeth=18, tooth_depth=5):
    root = d / 2 - tooth_depth
    wheel = s3d.extrude(name, s3d.polygon(teeth, 2 * root), t, both=True)
    return add_teeth(wheel, root, d / 2, t, teeth)


def add_teeth(wheel, root, tip, thickness, count):
    angle = math.radians(360 / count)
    profile = s3d.poly([(0, 0), (root * math.cos(angle), -root * math.sin(angle)), (tip, 0)])
    tooth = s3d.extrude("tooth", profile, thickness, both=True)
    return s3d.join(wheel, s3d.at(tooth, on=s3d.ring(count, 0)))
