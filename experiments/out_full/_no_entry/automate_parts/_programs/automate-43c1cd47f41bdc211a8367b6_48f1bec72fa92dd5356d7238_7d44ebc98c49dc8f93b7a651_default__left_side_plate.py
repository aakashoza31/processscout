import math

import sand3d as s3d


def left_side_plate_alone():
    b0 = left_side_plate_body()
    return s3d.assembly("left_side_plate_alone", b0)


def left_side_plate_body():
    return s3d.group(
        "left_side_plate_body",
        s3d.transform(left_side_plate("left_side_plate"), x=0, y=0, z=138.02, rx=0, ry=0, rz=0),
    )


def left_side_plate(
    name,
    width=27.54,
    depth=229.64,
    height=276.04,
    wall=5,
    bore=70,
    boss_d=16,
    pin_bore=6,
    relief_z=67.1,
    relief_y=-36,
):
    back = -width / 2 + 2
    front = width / 2
    outline = plate_outline(depth, height)
    plate = s3d.extrude(
        name, outline, width - 2, on=s3d.Frame((back, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    plate = s3d.shell(plate, wall, open="+X")
    plate = add_boss(plate, back + wall, width - wall - 2, -28.83, 85.63, bore + 2 * wall)
    plate = add_boss(plate, back + wall, width - wall - 2, 19.29, -47.03, boss_d)
    plate = drill_plate(plate, front, -28.83, 85.63, bore)
    plate = drill_plate(plate, front, 19.29, -47.03, pin_bore)
    tool = s3d.at(
        s3d.box("upper rim relief", width, depth, height),
        x=width / 2 - 1.5,
        y=relief_y + depth / 2,
        z=relief_z,
    )
    plate = s3d.cut(plate, tool)
    return plate


def plate_outline(depth, height):
    sy = depth / 229.64
    sz = height / 276.04
    # Measured stations along the smooth, asymmetric moulded perimeter (y, z).
    perimeter = [
        (-29, 138),
        (-61, 126),
        (-78, 93),
        (-99, 42),
        (-112, -16),
        (-113, -65),
        (-96, -105),
        (-60, -130),
        (-20, -138),
        (26, -138),
        (65, -124),
        (99, -91),
        (111, -55),
        (105, -20),
        (84, 13),
        (52, 40),
        (27, 64),
        (18, 85),
        (11, 119),
        (-5, 134),
    ]
    return s3d.spline([(y * sy, z * sz) for y, z in perimeter], closed=True)


def add_boss(plate, x, length, y, z, diameter):
    boss = s3d.extrude(
        "bore collar", s3d.circle(diameter), length, on=s3d.Frame((x, y, z), normal=(1, 0, 0))
    )
    return s3d.join(plate, boss)


def drill_plate(plate, x, y, z, diameter):
    return s3d.hole(plate, diameter, on=s3d.Frame((x, y, z), normal=(1, 0, 0)))
