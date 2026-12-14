import math

import sand3d as s3d


def angled_mounting_plate_alone():
    b0 = angled_mounting_plate_body()
    return s3d.assembly("angled_mounting_plate_alone", b0)


def angled_mounting_plate_body():
    return s3d.group(
        "angled_mounting_plate_body",
        s3d.transform(
            angled_mounting_plate("angled_mounting_plate"), x=0, y=0, z=42.5, rx=0, ry=0, rz=0
        ),
    )


def angled_mounting_plate(name, w=65, t=20, h=85):
    left = -w / 2
    bottom = -h / 2
    nose_x = 12.5
    tangent_x = nose_x + 10 * 2**0.5
    tangent_z = 10 * 2**0.5
    shoulder = -2.5
    outline = s3d.poly(
        [
            (left, bottom),
            (shoulder, bottom),
            (tangent_x, -tangent_z),
            (tangent_x, tangent_z),
            (shoulder, h / 2),
            (left, h / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    lobe = s3d.at(s3d.extrude("nose", s3d.circle(40), t, both=True), x=nose_x, rx=90)
    s3d.join(plate, lobe)
    s3d.hole(plate, 5, on=s3d.Frame((-12.5, 0, -32.5), normal=(0, 1, 0)))
    s3d.hole(plate, 5, on=s3d.Frame((-12.5, 0, 32.5), normal=(0, 1, 0)))
    s3d.hole(plate, 15, on=s3d.Frame((nose_x, 0, 0), normal=(0, 1, 0)))
    s3d.hole(plate, 6, depth=15, on=s3d.Frame((-24.5, 2.5, 34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 6, depth=15, on=s3d.Frame((-24.5, 2.5, -34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 10, depth=5, on=s3d.Frame((-24.5, -7.5, 34.5), normal=(0, 1, 0)))
    s3d.hole(plate, 10, depth=5, on=s3d.Frame((-24.5, -7.5, -34.5), normal=(0, 1, 0)))
    return plate
