import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def perforated_plate(
    name,
    w=23.8,
    d=34.8,
    t=6,
    pad_d=4.8,
    mount_pitch=19,
    mount_y=15,
    bore_d=2,
    pitch=2,
    hole_d=1,
    ledge_x=-1.28,
    ledge_y=11.95,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t / 2)
    ledge = s3d.at(
        s3d.box("perforation ledge", w / 2 - ledge_x, d / 2 - ledge_y, hole_d),
        x=(w / 2 + ledge_x) / 2,
        y=(d / 2 + ledge_y) / 2,
        z=-hole_d,
    )
    plate = s3d.join(plate, ledge)
    foot = s3d.at(corner_pad("left foot", pad_d, t / 2), x=-mount_pitch / 2, y=-mount_y, z=-t / 2)
    upper = s3d.transform(s3d.copy(foot), mirror="y")
    right = s3d.transform(s3d.copy(foot), mirror="x")
    plate = s3d.join(plate, foot, upper, right)
    drill_perforations(plate, hole_d, pitch, w / 2 - pitch * 3 - hole_d / 2, d / 2 - pitch * 1.5)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 1, mount_pitch).move(y=-mount_y))
    s3d.hole(plate, bore_d, on=(-mount_pitch / 2, mount_y))
    return plate


def corner_pad(name, diameter, height):
    radius = diameter / 2
    outline = s3d.poly(
        [
            (-radius, -radius),
            (0, -radius),
            s3d.arc(center=(0, 0), r=radius, start=270, end=180 + 360),
            (-radius, -radius),
        ]
    )
    return s3d.extrude(name, outline, height)


def drill_perforations(plate, diameter, pitch, x, y):
    return s3d.hole(plate, diameter, on=s3d.grid(6, 2, pitch, pitch).move(x=x, y=y))
