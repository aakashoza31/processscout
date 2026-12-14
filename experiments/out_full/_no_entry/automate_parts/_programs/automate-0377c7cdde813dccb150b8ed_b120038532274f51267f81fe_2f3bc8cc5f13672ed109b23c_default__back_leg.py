import math

import sand3d as s3d


def back_leg_alone():
    b0 = back_leg_body()
    return s3d.assembly("back_leg_alone", b0)


def back_leg_body():
    return s3d.group(
        "back_leg_body",
        s3d.transform(back_leg("back_leg"), x=0, y=0, z=255, rx=0, ry=0, rz=0),
    )


def back_leg(
    name,
    width=154.36,
    height=510,
    thickness=5,
    heel_radius=35,
    shoulder_radius=65,
    rail=50.3,
    bore_d=20,
):
    right = width / 2 - 1.5
    heel = 52.82
    shoulder = heel - shoulder_radius
    bottom = -height / 2
    top = height / 2
    profile = s3d.poly(
        [
            (right, bottom),
            (right, top),
            (30, top),
            (-49, 201),
            s3d.arc(center=(shoulder, 147.64), r=shoulder_radius, start=125, end=195),
            (heel - heel_radius * 0.966, -220 - heel_radius * 0.259),
            s3d.arc(center=(heel, -220), r=heel_radius, start=195, end=270),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = window(plate, [(-46, 162.33), (rail, 162.33), (rail, 204), (10, 205)], thickness, 10)
    plate = window(plate, [(-28, 122.33), (rail, 122.33), (rail, 23), (-7, 32)], thickness, 12)
    plate = window(plate, [(5, -10), (rail, -18), (rail, -159), (40, -159)], thickness, 5)
    plate = s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, 139.81, on=s3d.Frame((heel, 70.045, 0))))
    plate = s3d.hole(plate, 11, on=(38, 235))
    return s3d.transform(plate, rx=90, rz=90)


def window(plate, points, thickness, radius):
    return s3d.pocket(
        plate,
        s3d.poly(points, fillet=radius),
        depth=thickness * 2,
        on=s3d.Frame((0, 0, thickness / 2)),
    )
