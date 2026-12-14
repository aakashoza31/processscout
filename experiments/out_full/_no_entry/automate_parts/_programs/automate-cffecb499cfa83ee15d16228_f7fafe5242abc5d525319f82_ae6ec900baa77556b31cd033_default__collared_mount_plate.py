import math

import sand3d as s3d


def collared_mount_plate_alone():
    b0 = collared_mount_plate_body()
    return s3d.assembly("collared_mount_plate_alone", b0)


def collared_mount_plate_body():
    return s3d.group(
        "collared_mount_plate_body",
        s3d.transform(
            collared_mount_plate("collared_mount_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0
        ),
    )


def collared_mount_plate(
    name,
    w=99.06,
    d=132.08,
    h=25.4,
    t=5.08,
    pitch=59.69,
    ear_d=12.7,
    hole_d=4.32,
    collar_d=73.66,
    bore_d=66.04,
    collar_y=-24.13,
    notch_y=33.02,
):
    side = (w - ear_d) / 2
    notch_x = -collar_y
    lip_x = side - ear_d / 2
    outline = s3d.poly(
        [
            (-side, -d / 2),
            (side, -d / 2),
            (side, d / 2),
            (lip_x, d / 2),
            (notch_x, notch_y),
            (-notch_x, notch_y),
            (-lip_x, d / 2),
            (-side, d / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    plate = mounting_ears(plate, side, pitch, ear_d, hole_d, t, -h / 2)
    collar = s3d.at(s3d.cylinder("collar", collar_d, h - t), y=collar_y, z=-h / 2 + t)
    plate = s3d.join(plate, collar)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, collar_y, h / 2)))
    return plate


def mounting_ears(plate, side, pitch, diameter, bore, thickness, bottom):
    frames = s3d.grid(2, 3, 2 * side, pitch)
    ears = s3d.at(s3d.cylinder("ear", diameter, thickness), on=frames, z=bottom)
    plate = s3d.join(plate, ears)
    return s3d.hole(plate, bore, on=frames)
