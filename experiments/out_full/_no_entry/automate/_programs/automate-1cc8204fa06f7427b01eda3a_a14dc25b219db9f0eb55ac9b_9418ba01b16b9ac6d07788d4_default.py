import sand3d as s3d
import math


def rotary_linkage():
    part_a = part_a_body()
    part_f_body = spinning_body(part_a, "part_f_body", x=-40, y=-25, z=62, rx=90, ry=-0.02)
    return s3d.assembly("rotary_linkage", part_a, part_f_body, part_f_body=part_f_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_f_body = s3d.at(part_f_body_body(name), on=frame)
    s3d.joint(f"{name}_spin", part_f_body, frame, kind="continuous")
    return part_f_body


def part_a_body():
    drive_wheel_piece = s3d.transform(drive_wheel("drive_wheel_piece"), x=-40.11, y=0, z=62, ry=-0.02)
    recessed_cup_piece = s3d.transform(recessed_cup("recessed_cup_piece"), x=80, y=0, z=62.04, ry=-0.02)
    connecting_shaft_piece = s3d.transform(connecting_shaft("connecting_shaft_piece"), x=20, y=0, z=62.02, ry=-0.02)
    support_post_2_piece = s3d.transform(support_post("support_post_2_piece"), x=-40, y=0, z=62)
    return s3d.group("part_a_body", drive_wheel_piece, recessed_cup_piece, connecting_shaft_piece, support_post_2_piece)


def part_f_body_body(name):
    left_guide_rod_piece = s3d.transform(left_guide_rod(f"{name}_left_guide_rod"), x=0, y=2, z=-49, rx=-90, rz=-0.02)
    support_post_piece = s3d.transform(support_post(f"{name}_support_post"), x=0.02, y=50, z=-25, rx=90)
    mounting_plate_piece = s3d.transform(
        mounting_plate(f"{name}_mounting_plate"), x=29.98, y=-52.01, z=-25, rx=-90, rz=-0.02
    )
    right_guide_rod_piece = s3d.transform(right_guide_rod(f"{name}_right_guide_rod"), x=0, y=2, z=-1, rx=-90, rz=-0.02)
    return s3d.group(name, left_guide_rod_piece, support_post_piece, mounting_plate_piece, right_guide_rod_piece)


def drive_wheel(
    name,
    diameter=50,
    thickness=16,
    bore_d=10.2,
    radial_d=8,
    groove_r=2.5,
    radial_depth=15,
    axis_x=0.11,
):
    radius = diameter / 2
    half = thickness / 2
    outline = s3d.poly(
        [
            (0, -half),
            (radius, -half),
            (radius, -groove_r),
            s3d.arc(center=(radius, 0), r=groove_r, start=-90, end=-270),
            (radius, half),
            (0, half),
        ]
    )
    wheel = s3d.at(s3d.revolve(name, outline), rx=90, x=axis_x)
    wheel = axle_bore(wheel, bore_d, thickness, axis_x)
    wheel = radial_bore(wheel, radial_d, radial_depth, radius + axis_x)
    return wheel


def axle_bore(wheel, diameter, thickness, axis_x):
    return s3d.hole(wheel, diameter, on=s3d.Frame(origin=(axis_x, thickness / 2, 0), normal=(0, 1, 0)))


def radial_bore(wheel, diameter, depth, outside_x):
    return s3d.hole(wheel, diameter, depth=depth, on=s3d.Frame(origin=(outside_x, 0, 0), normal=(1, 0, 0)))


def recessed_cup(name, diameter=40, height=20, bore_d=8, bowl_d=30):
    cup = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    bowl = s3d.at(s3d.sphere("bowl", bowl_d), z=16 - bowl_d / 2)
    s3d.cut(cup, bowl)
    s3d.hole(cup, bore_d, depth=10, on=s3d.bbox(cup, "-X"))
    return cup


def left_guide_rod(name, diameter=16, length=120, bore_d=10, bore_depth=9):
    rod = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_depth, both=True), rx=90)
    s3d.cut(rod, s3d.at(s3d.copy(bore), y=-3.5, z=-2), s3d.at(s3d.copy(bore), y=-3.5, z=48))
    return rod


def connecting_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 100.0, both=True), ry=90)


def support_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 50.0, both=True), rx=90)


def mounting_plate(name, length=180, width=80, thickness=20, bore_d=16):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-30, -24), (-30, 24)])
    return plate


def right_guide_rod(name, diameter=16, length=120, bore_diameter=10, bore_depth=9):
    rod = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    drill_bores(rod, bore_diameter, bore_depth, length)
    return rod


def drill_bores(rod, diameter, depth, length):
    first = s3d.at(s3d.cylinder("bore_tool", diameter, depth), y=3.5, z=-2, rx=90)
    second = s3d.at(s3d.cylinder("bore_tool", diameter, depth), y=3.5, z=length / 2 - 12, rx=90)
    s3d.cut(rod, first, second)
