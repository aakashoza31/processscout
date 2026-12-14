import math

import sand3d as s3d


def side_plate_alone():
    b0 = side_plate_body()
    return s3d.assembly("side_plate_alone", b0)


def side_plate_body():
    return s3d.group(
        "side_plate_body",
        s3d.transform(side_plate("side_plate"), x=0, y=0, z=8.93, rx=0, ry=0, rz=0),
    )


def side_plate(
    name,
    thickness=4,
    width=12.04,
    height=17.85,
    upper_d=6.87,
    upper_y=0.84,
    lower_z=-2.9,
    relief_d=10,
    right_y=9.02,
    right_z=3.43,
    left_y=-7.58,
    left_z=5.1,
    small_bore=2,
    large_bore=3,
    web=1,
):
    upper_z = height / 2 - upper_d / 2
    lower = (0, lower_z)
    upper = (upper_y, upper_z)
    right = (right_y, right_z)
    left = (left_y, left_z)
    a = direction(lower, left)
    b = direction(lower, right)
    c = direction(upper, right)
    d = direction(upper, left) + 360
    outline = s3d.poly(
        [
            s3d.arc(center=lower, r=width / 2, start=a, end=b + 360),
            s3d.arc(center=right, r=relief_d / 2, start=b + 180, end=c + 180),
            s3d.arc(center=upper, r=upper_d / 2, start=c, end=d),
            s3d.arc(center=left, r=relief_d / 2, start=d - 180, end=a - 180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = blind_bore(plate, small_bore, thickness, web, upper_y, upper_z)
    plate = blind_bore(plate, large_bore, thickness, web, 0, lower_z)
    return s3d.at(plate, rx=90, rz=90)


def direction(origin, target):
    return math.degrees(math.atan2(target[1] - origin[1], target[0] - origin[0]))


def blind_bore(plate, diameter, thickness, web, y, z):
    return s3d.hole(plate, diameter, on=s3d.Frame((y, z, thickness / 2)), depth=thickness - web)
