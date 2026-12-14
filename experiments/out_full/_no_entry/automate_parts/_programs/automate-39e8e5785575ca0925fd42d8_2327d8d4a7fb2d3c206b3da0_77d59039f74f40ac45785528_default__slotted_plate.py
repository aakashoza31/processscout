import math

import sand3d as s3d


def slotted_plate_alone():
    b0 = slotted_plate_body()
    return s3d.assembly("slotted_plate_alone", b0)


def slotted_plate_body():
    return s3d.group(
        "slotted_plate_body",
        s3d.transform(slotted_plate("slotted_plate"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def slotted_plate(
    name,
    w=235.53,
    d=175.25,
    t=25,
    left_depth=53.87,
    left_width=15,
    bottom_x=-55.77,
    bottom_width=25,
    bottom_depth=53.78,
    top_x=4.35,
    top_width=12,
    top_depth=50,
    right_depth=51.5,
    right_width=25,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    edge_notch(plate, -w / 2 + left_depth / 2, 0.02, left_depth, left_width)
    edge_notch(
        plate, bottom_x + bottom_width / 2, -d / 2 + bottom_depth / 2, bottom_width, bottom_depth
    )
    edge_notch(plate, top_x + top_width / 2, d / 2 - top_depth / 2, top_width, top_depth)
    edge_notch(plate, w / 2 - right_depth / 2, -7.4 - right_width / 2, right_depth, right_width)
    curved_relief(plate, d, t)
    return plate


def edge_notch(plate, x, y, width, length):
    s3d.pocket(plate, s3d.rect(width, length), on=plate.face("top").move(x=x, y=y))


def curved_relief(plate, depth, thickness):
    # Surveyed stations on the two freeform walls of the open S relief.
    wall_right = s3d.spline(
        [
            (11.6, 6),
            (8, -2),
            (5.5, -10.9),
            (16, -24),
            (26.5, -39.7),
            (28.7, -54),
            (21.5, -69.5),
            (7.2, -84.3),
            (6.6, -depth / 2 - 1),
        ]
    )
    wall_left = s3d.spline(
        [
            (-18.8, -depth / 2 - 1),
            (-17.7, -78.8),
            (-10.5, -66.7),
            (3.3, -52.9),
            (-4.4, -41.4),
            (-16.6, -24.8),
            (-18.8, -13.8),
            (-18.8, -3.8),
            (-11.6, 16),
        ]
    )
    profile = s3d.poly([(-11.6, 16), (11.6, 6), wall_right, (-18.8, -depth / 2 - 1), wall_left])
    s3d.cut(plate, s3d.extrude("relief", profile, thickness + 2, both=True))
