import math

import sand3d as s3d


def rotor_wheel_alone():
    b0 = rotor_wheel_body()
    return s3d.assembly("rotor_wheel_alone", b0)


def rotor_wheel_body():
    return s3d.group(
        "rotor_wheel_body",
        s3d.transform(rotor_wheel("rotor_wheel"), x=0, y=0, z=54.49, rx=0, ry=0, rz=0),
    )


def rotor_wheel(
    name,
    thickness=15,
    body_d=70,
    lobe1_d=38.65,
    lobe2_d=43.8,
    lobe3_d=44.11,
    bore_d=40,
    bore_depth=5,
):
    body = wheel_disc(name, body_d, thickness, -16.44, -19.49)
    first = wheel_disc("lower_lobe", lobe1_d, thickness, 32.11, -2.17)
    second = wheel_disc("middle_lobe", lobe2_d, thickness, 21.57, 19.74)
    third = wheel_disc("upper_lobe", lobe3_d, thickness, 0.7, 32.44)
    body = s3d.join(body, first, second, third)
    return segment_pocket(body, bore_d, bore_depth, thickness, -16.44, -19.49)


def wheel_disc(name, diameter, thickness, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), ry=90, y=y, z=z)


def segment_pocket(body, diameter, depth, thickness, y, z):
    slope = math.degrees(math.atan2(0.32, 0.95))
    start = 180 + slope - (210 - 180) / 2
    outline = s3d.poly([s3d.arc(r=diameter / 2, start=start, end=start + 210)])
    face = s3d.Frame((thickness / 2, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.pocket(body, outline, depth=depth, on=face)
