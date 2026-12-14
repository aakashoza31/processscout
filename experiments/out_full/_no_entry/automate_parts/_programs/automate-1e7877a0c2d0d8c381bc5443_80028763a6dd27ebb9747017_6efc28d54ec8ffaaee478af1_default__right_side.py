import math

import sand3d as s3d


def right_side_alone():
    b0 = right_side_body()
    return s3d.assembly("right_side_alone", b0)


def right_side_body():
    return s3d.group(
        "right_side_body",
        s3d.transform(right_side("right_side"), x=0, y=0, z=500, rx=0, ry=0, rz=0),
    )


def right_side(name, width=550, thickness=36, height=1000, hole_d=4):
    plate = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 4, width - 65, (height - 200) / 3).turn(rx=90))
    return plate
