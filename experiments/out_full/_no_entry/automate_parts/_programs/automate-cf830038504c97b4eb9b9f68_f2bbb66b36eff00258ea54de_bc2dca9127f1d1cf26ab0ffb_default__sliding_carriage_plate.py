import math

import sand3d as s3d


def sliding_carriage_plate_alone():
    b0 = sliding_carriage_plate_body()
    return s3d.assembly("sliding_carriage_plate_alone", b0)


def sliding_carriage_plate_body():
    return s3d.group(
        "sliding_carriage_plate_body",
        s3d.transform(
            sliding_carriage_plate("sliding_carriage_plate"), x=0, y=0, z=27.88, rx=0, ry=0, rz=0
        ),
    )


def sliding_carriage_plate(
    name,
    width=152.4,
    depth=127.63,
    thickness=55.75,
    outer_d=133.35,
    bore_d=82.2,
    lower_d=32,
    upper_d=45,
    lug_d=38.1,
    hex_d=27,
):
    cx = -9.52
    cy = 0.94
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thickness, both=True), x=cx, y=cy)
    lug = s3d.at(s3d.extrude("lug", s3d.circle(lug_d), thickness, both=True), x=57.15, y=cy)
    s3d.join(plate, lug)
    s3d.hole(plate, bore_d, on=(cx, cy))
    s3d.hole(plate, upper_d, on=(cx, 67.61))
    s3d.hole(plate, lower_d, on=(cx, -65.74))
    hex_tool = s3d.at(
        s3d.extrude("hex_tool", s3d.polygon(6, hex_d), thickness, both=True), x=57.15, y=cy
    )
    s3d.cut(plate, hex_tool)
    return plate
