import math

import sand3d as s3d


def yoke_alone():
    b0 = yoke_body()
    return s3d.assembly("yoke_alone", b0)


def yoke_body():
    return s3d.group(
        "yoke_body",
        s3d.transform(yoke("yoke"), x=0, y=0, z=18.5, rx=0, ry=0, rz=0),
    )


def yoke(name, w=29.54, t=5, h=37, upper_d=25.5, lower_d=8.5, heel_d=18, lip_r=1):
    top = h / 2
    heel = -top + heel_d / 2
    r = upper_d / 2
    cap_z = top - lip_r
    cap_x = math.sqrt((r + lip_r) ** 2 - lip_r**2)
    angle = math.degrees(math.asin(lip_r / (r + lip_r)))
    slope = math.degrees(math.atan((w / 2 - heel_d / 2) / (top - heel)))
    a = math.radians(slope)
    x = heel_d / 2 * math.cos(a)
    z = heel - heel_d / 2 * math.sin(a)
    outline = s3d.poly(
        [
            (x, z),
            (cap_x + lip_r * math.cos(a), cap_z - lip_r * math.sin(a)),
            s3d.arc(center=(cap_x, cap_z), r=lip_r, start=-slope, end=180 - angle),
            s3d.arc(center=(0, top), r=r, start=360 - angle, end=180 + angle),
            s3d.arc(center=(-cap_x, cap_z), r=lip_r, start=angle, end=180 + slope),
            (-x, z),
            s3d.arc(center=(0, heel), r=heel_d / 2, start=180 + slope, end=360 - slope),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = lower_bore(plate, lower_d, heel)
    return s3d.at(plate, rx=90)


def lower_bore(plate, diameter, height):
    return s3d.hole(plate, diameter, on=(0, height))
