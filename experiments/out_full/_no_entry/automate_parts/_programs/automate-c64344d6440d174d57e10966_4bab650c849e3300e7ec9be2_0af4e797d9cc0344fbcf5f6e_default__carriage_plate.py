import math

import sand3d as s3d


def carriage_plate_alone():
    b0 = carriage_plate_body()
    return s3d.assembly("carriage_plate_alone", b0)


def carriage_plate_body():
    return s3d.group(
        "carriage_plate_body",
        s3d.transform(carriage_plate("carriage_plate"), x=0, y=0, z=5.54, rx=0, ry=0, rz=0),
    )


def carriage_plate(name, w=55, d=58, t=11, skin=4, hole_d=4.2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = underside(plate, w, d, t, skin)
    bosses = s3d.at(
        s3d.cylinder("mounting pads", 7, 2),
        on=s3d.grid(1, 2, 0, 20, on=s3d.Frame(origin=(-23.96, 0, 0.5))),
    )
    s3d.join(plate, bosses)
    plate = window_cut(plate, t)
    plate = mounting_holes(plate, hole_d)
    return plate


def mounting_holes(plate, diameter):
    s3d.hole(plate, diameter, on=s3d.grid(2, 2, 46.5, 20, on=s3d.Frame(origin=(-0.71, 0, 0))))
    s3d.hole(plate, diameter / 3, on=s3d.grid(2, 1, 28, on=s3d.Frame(origin=(-1.75, 13, 0))))
    return plate


def window_cut(plate, height):
    tool = s3d.extrude("window", s3d.rect(23.5, 13), height * 2, both=True)
    s3d.cut(plate, s3d.at(tool, x=-1.75, y=13))
    tool = s3d.extrude("window ledge", s3d.rect(33.5, 13), height)
    s3d.cut(plate, s3d.at(tool, x=-1.75, y=13, z=-0.5))
    return plate


def underside(plate, width, depth, height, skin):
    relief_depth = height - skin
    # Measured boundary of the asymmetric milled motor clearance, in millimetres.
    milling_boundary = [
        (-24, -3.5),
        (-13.5, 6.5),
        (-6.5, 0),
        (-2.2, 0),
        s3d.arc(center=(-2.2, 15.4), r=15.4, start=270, end=302),
        (6, 3),
        (16.8, 3),
        (16.8, -15.5),
        (15.3, -15.5),
        (12.4, -20),
        (12.4, -26),
        (8.4, -26),
        (8.4, -20),
        s3d.tangent_arc((7.4, -19)),
        (-2.5, -19),
        (-6.5, -24),
        (-6.5, -26),
        (-11, -26),
        (-18, -19.5),
        (-12.8, -14),
    ]
    tool = s3d.extrude("relief", s3d.poly(milling_boundary), relief_depth)
    s3d.cut(plate, s3d.at(tool, z=-height / 2))
    right = s3d.extrude("side clearance", s3d.rect(width / 2 - 16, depth), 5)
    s3d.cut(plate, s3d.at(right, x=(width / 2 + 16) / 2, z=-height / 2))
    left = s3d.extrude("edge rebate", s3d.rect(3, depth), relief_depth)
    s3d.cut(plate, s3d.at(left, x=-width / 2 + 1.5, z=-height / 2))
    corner = s3d.extrude("corner clearance", s3d.rect(4.29, 8), relief_depth)
    s3d.cut(plate, s3d.at(corner, x=-24.5 + 4.29 / 2, y=-depth / 2 + 4, z=-height / 2))
    rear = s3d.extrude("rear clearance", s3d.rect(width * 2, 9.5), 5)
    s3d.cut(plate, s3d.at(rear, y=depth / 2 - 9.5 / 2, z=-height / 2))
    tongue = s3d.extrude("rear tongue", s3d.rect(12, 8), 5)
    s3d.join(plate, s3d.at(tongue, x=-2.5, y=23.5, z=-3.5))
    rebate = s3d.extrude("rear lip", s3d.rect(width * 2, 1.5), relief_depth)
    s3d.cut(plate, s3d.at(rebate, y=depth / 2 - 1.5 / 2, z=-height / 2))
    return plate
