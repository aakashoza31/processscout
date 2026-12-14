import math

import sand3d as s3d


def moving_jaw_plate_alone():
    b0 = moving_jaw_plate_body()
    return s3d.assembly("moving_jaw_plate_alone", b0)


def moving_jaw_plate_body():
    return s3d.group(
        "moving_jaw_plate_body",
        s3d.transform(moving_jaw_plate("moving_jaw_plate"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def moving_jaw_plate(name, width=31, height=21, thickness=1.5, web=0.5, lip=0.5):
    half_height = height / 2
    outer_x = thickness / 2
    inner_x = outer_x - web
    back_x = -outer_x
    section = s3d.poly(
        [
            (back_x, -half_height),
            (outer_x, -half_height),
            (outer_x, half_height),
            (back_x, half_height),
            (back_x, half_height - lip),
            (inner_x, half_height - lip),
            (inner_x, -half_height + lip),
            (back_x, -half_height + lip),
        ]
    )
    plate = s3d.extrude(name, section, width, both=True)
    return s3d.at(plate, rx=90)
