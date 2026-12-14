import math

import sand3d as s3d


def turntable_plate_alone():
    b0 = turntable_plate_body()
    return s3d.assembly("turntable_plate_alone", b0)


def turntable_plate_body():
    return s3d.group(
        "turntable_plate_body",
        s3d.transform(turntable_plate("turntable_plate"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def turntable_plate(name, width=152.4, bore_d=120, rim_d=145.02, thickness=4):
    base_h = thickness / 2
    rim_h = thickness / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), base_h, both=True), z=-thickness / 4)
    rim = s3d.at(s3d.extrude("rim", s3d.circle(rim_d), rim_h, both=True), z=thickness / 4)
    s3d.hole(plate, bore_d, depth=thickness)
    s3d.hole(rim, bore_d, depth=rim_h)
    s3d.join(plate, rim)
    s3d.hole(plate, 5, on=s3d.grid(2, 2, width - 12, width - 12), depth=base_h)
    return plate
