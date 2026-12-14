import math

import sand3d as s3d


def dragster_chassis_alone():
    b0 = dragster_chassis_body()
    return s3d.assembly("dragster_chassis_alone", b0)


def dragster_chassis_body():
    return s3d.group(
        "dragster_chassis_body",
        s3d.transform(dragster_chassis("dragster_chassis"), x=0, y=0, z=28.71, rx=0, ry=0, rz=0),
    )


def dragster_chassis(
    name,
    w=42.86,
    length=239.66,
    h=55.66,
    radius=5.08,
    axle_d=3.17,
    socket_d=19.05,
    socket_depth=50.8,
):
    back = -length / 2
    bottom = -27.04
    outline = s3d.poly(
        [
            (back, bottom),
            (length / 2, bottom),
            (length / 2, -19),
            (108, -13.5),
            (20, -0.87),
            (0, -0.87),
            (-52, 20.87),
            (back, bottom + h),
        ]
    )
    chassis = s3d.extrude(name, outline, w, both=True)
    chassis = s3d.at(chassis, rx=90, rz=90)
    chassis = s3d.fillet(chassis, radius)
    chassis = nose_shape(chassis, w, length, h, 57.95)
    chassis = rear_socket(chassis, socket_d, socket_depth, back, 4.09)
    chassis = axle_bores(chassis, axle_d, w, -95.22, 70.14, -17.52)
    return chassis


def nose_shape(ob, width, length, height, shoulder):
    half = width / 2
    tip = length / 2
    profile = s3d.poly(
        [
            (-half, -tip),
            (half, -tip),
            (half, shoulder),
            s3d.spline(
                [(half, shoulder), (half - radius_value(width), tip - width / 2), (0, tip)],
                tangents=((0, 1), (-1, 1)),
            ),
            s3d.spline(
                [(0, tip), (-half + radius_value(width), tip - width / 2), (-half, shoulder)],
                tangents=((-1, -1), (0, -1)),
            ),
            (-half, -tip),
        ]
    )
    tool = s3d.extrude("nose envelope", profile, height * 2, both=True)
    return s3d.intersect(ob, tool)


def radius_value(width):
    return width / 2 / 2 / 2


def rear_socket(ob, diameter, depth, back, height):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.Frame((0, back, height), (0, -1, 0)))


def axle_bores(ob, diameter, width, rear, front, height):
    return s3d.hole(
        ob,
        diameter,
        on=[
            s3d.Frame((width / 2, rear, height), (1, 0, 0)),
            s3d.Frame((width / 2, front, height), (1, 0, 0)),
        ],
    )
