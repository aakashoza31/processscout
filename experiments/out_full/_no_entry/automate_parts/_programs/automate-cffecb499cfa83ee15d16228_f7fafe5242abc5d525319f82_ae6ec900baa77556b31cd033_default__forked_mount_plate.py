import math

import sand3d as s3d


def forked_mount_plate_alone():
    b0 = forked_mount_plate_body()
    return s3d.assembly("forked_mount_plate_alone", b0)


def forked_mount_plate_body():
    return s3d.group(
        "forked_mount_plate_body",
        s3d.transform(forked_mount_plate("forked_mount_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def forked_mount_plate(name, w=99.06, d=132.08, t=5.08, bore_d=66.04, hole_d=4.32, pitch=59.69):
    x = w / 2 - 6.35
    y = d / 2
    ear_d = 12.7
    shoulder = 18.0
    notch_y = 33.02
    outline = s3d.poly(
        [
            (-x, -y),
            (x, -y),
            (x, y - 6.35),
            (x - shoulder, notch_y),
            (-x + shoulder, notch_y),
            (-x, y - 6.35),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=7.62)
    ears = s3d.at(s3d.cylinder("ear", ear_d, t), z=7.62)
    frames = s3d.grid(2, 3, 2 * x, pitch)
    ears = s3d.at(ears, on=frames)
    s3d.join(plate, ears)
    hub = s3d.at(s3d.cylinder("hub", 73.66, 20.32), z=-12.7, y=-24.13)
    s3d.join(plate, hub)
    s3d.hole(plate, bore_d, on=(0, -24.13))
    s3d.hole(plate, hole_d, on=frames)
    return plate
