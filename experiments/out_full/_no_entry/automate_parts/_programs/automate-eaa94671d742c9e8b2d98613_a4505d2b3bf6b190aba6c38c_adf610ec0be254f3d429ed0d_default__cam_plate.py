import math

import sand3d as s3d


def cam_plate_alone():
    b0 = cam_plate_body()
    return s3d.assembly("cam_plate_alone", b0)


def cam_plate_body():
    return s3d.group(
        "cam_plate_body",
        s3d.transform(cam_plate("cam_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def cam_plate(name, width=80.23, depth=75.99, thickness=10, bore=22, land_width=14, land_depth=9):
    half = cam_outline(width, depth)
    plate = s3d.at(s3d.extrude(name, half, thickness * 0.7), z=-thickness / 2)
    plate = s3d.join(plate, s3d.transform(s3d.copy(plate), mirror="x"))
    plate = s3d.hole(plate, bore, on=(0, -0.22))
    land = s3d.extrude("land", s3d.ellipse(land_width, land_depth), thickness * 0.3)
    land = s3d.at(land, x=bore * 0.68, y=-land_depth / 2, z=thickness * 0.2, rz=-20)
    return s3d.join(plate, land, s3d.transform(s3d.copy(land), mirror="x"))


def cam_outline(width, depth):
    a = width / 2
    b = depth / 2
    return s3d.poly(
        [
            (0, b * 0.67),
            s3d.spline(
                [
                    (0, b * 0.67),
                    (a * 0.34, b * 0.66),
                    (a * 0.9, b),
                    (a * 0.99, b * 0.91),
                    (a * 0.91, b * 0.15),
                    (a * 0.96, -b * 0.25),
                    (a * 0.88, -b * 0.55),
                    (a * 0.57, -b * 0.76),
                    (a * 0.4, -b * 0.9),
                    (a * 0.25, -b * 0.93),
                    (0, -b),
                ]
            ),
            (0, b * 0.67),
        ]
    )
