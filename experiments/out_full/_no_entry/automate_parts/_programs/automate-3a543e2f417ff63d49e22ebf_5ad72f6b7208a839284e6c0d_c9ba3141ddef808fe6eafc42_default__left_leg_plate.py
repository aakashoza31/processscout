import math

import sand3d as s3d


def left_leg_plate_alone():
    b0 = left_leg_plate_body()
    return s3d.assembly("left_leg_plate_alone", b0)


def left_leg_plate_body():
    return s3d.group(
        "left_leg_plate_body",
        s3d.transform(left_leg_plate("left_leg_plate"), x=0, y=0, z=9.65, rx=0, ry=0, rz=0),
    )


def left_leg_plate(name, w=20.32, h=19.05, angle=10, bore_d=6.76, back_y=-1.093, bore_z=-1.75):
    t = h * math.tan(math.radians(angle))
    profile = s3d.poly([(back_y, -h / 2), (back_y + t, h / 2), (back_y, h / 2)])
    plate = s3d.extrude(name, profile, w, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    return drill_plate(plate, bore_d, back_y, bore_z, angle)


def drill_plate(plate, diameter, back_y, height, angle):
    frame = s3d.Frame(
        origin=(0, back_y, height),
        normal=(0, -math.cos(math.radians(angle)), math.sin(math.radians(angle))),
    )
    return s3d.hole(plate, diameter, on=frame)
