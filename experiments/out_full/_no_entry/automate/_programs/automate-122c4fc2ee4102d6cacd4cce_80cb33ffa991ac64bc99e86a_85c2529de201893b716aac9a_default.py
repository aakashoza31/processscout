import sand3d as s3d
import math


def parallel_roller_assembly():
    square_bar_support = square_bar_support_body()
    rotating_roller = roller(square_bar_support, "rotating_roller", x=71.12, y=24.58, z=26.54, ry=90)
    return s3d.assembly("parallel_roller_assembly", square_bar_support, rotating_roller)


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_roller = s3d.at(rotating_roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_roller, frame, kind="continuous")
    return rotating_roller


def square_bar_support_body():
    square_bar_piece = square_bar("square_bar_piece")
    square_bore_wheel_1 = s3d.transform(
        square_bore_wheel("square_bar_support_square_bore_wheel_1"), x=61.98, y=-26.18, z=14.94, ry=90
    )
    round_shaft_piece = s3d.transform(round_shaft("round_shaft"), x=2.94, y=24.58, z=26.54)
    square_bore_wheel_2 = s3d.transform(
        square_bore_wheel("square_bar_support_square_bore_wheel_2"), x=-68.02, y=-26.03, z=14.94, ry=90
    )
    square_bar_piece = s3d.transform(square_bar_piece, x=-3.02, y=-27.7, z=14.79)
    return s3d.group(
        "square_bar_support", square_bar_piece, square_bore_wheel_1, round_shaft_piece, square_bore_wheel_2
    )


def rotating_roller_body(name):
    round_bore_wheel_1 = s3d.transform(round_bore_wheel(f"{name}_round_bore_wheel_1"), x=0, y=1.51, z=-133.17)
    round_bore_wheel_2 = s3d.transform(round_bore_wheel(f"{name}_round_bore_wheel_2"), x=0, y=1.51, z=-3.18)
    return s3d.group(name, round_bore_wheel_1, round_bore_wheel_2)


def square_bar(name):
    return s3d.extrude(name, s3d.rect(136.35, 9.0), 9.0, both=True)


def square_bore_wheel(name, diameter=29.8, thickness=6.35, bore=9.3, center_y=-1.51):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), y=center_y)
    clip = s3d.at(
        s3d.extrude("clip", s3d.rect(diameter * 2, diameter), thickness * 2, both=True),
        y=-13.39 - diameter / 2,
    )
    s3d.cut(wheel, clip)
    opening = s3d.at(s3d.extrude("square_bore", s3d.rect(bore, bore), thickness * 2, both=True), y=center_y)
    s3d.cut(wheel, opening)
    return wheel


def round_bore_wheel(name, diameter=29.8, depth=26.77, thickness=6.35, bore_d=9.25):
    offset_y = -1.51
    chord_y = -13.39
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    wheel = s3d.at(wheel, y=offset_y)
    trim = s3d.extrude("trim", s3d.rect(diameter * 2, diameter), thickness + 2, both=True)
    trim = s3d.at(trim, y=chord_y - diameter / 2)
    wheel = s3d.cut(wheel, trim)
    s3d.hole(wheel, bore_d, on=(0, offset_y))
    return wheel


def round_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(9.0), 136.35, both=True), ry=90)
