import sand3d as s3d
import math


def towel_rack():
    part_d = part_d_body()
    first_rack_arm = towel_bar(part_d, "first_rack_arm", x=-0.04, y=391.36, z=391.2)
    second_rack_arm = towel_bar(part_d, "second_rack_arm", x=-0.04, y=391.36, z=196.89, rz=-0.14)
    third_rack_arm = towel_bar(part_d, "third_rack_arm", x=-0.04, y=391.36, z=584.24)
    fourth_rack_arm = towel_bar(part_d, "fourth_rack_arm", x=-0.04, y=391.36, z=294.67)
    fifth_rack_arm = towel_bar(first_rack_arm, "fifth_rack_arm", z=97.15)
    return s3d.assembly(
        "towel_rack", part_d, first_rack_arm, second_rack_arm, third_rack_arm, fourth_rack_arm, fifth_rack_arm
    )


def part_d_body():
    spacer_sleeve_1 = s3d.transform(spacer_sleeve("spacer_sleeve_1"), x=-0.04, y=391.36, z=628.69)
    upper_mounting_plate = s3d.transform(upper_mounting_plate_part("upper_mounting_plate"), x=-0.04, y=407.24, z=635.04)
    support_post_piece = s3d.transform(support_post("support_post"), x=-0.04, y=391.36, z=342.94)
    lower_mounting_plate_piece = s3d.transform(lower_mounting_plate("lower_mounting_plate"), x=-0.04, y=407.24, z=50.84)
    spacer_sleeve_2 = s3d.transform(spacer_sleeve("spacer_sleeve_2"), x=-0.04, y=391.36, z=57.19)
    return s3d.group(
        "part_d_body",
        spacer_sleeve_1,
        upper_mounting_plate,
        support_post_piece,
        lower_mounting_plate_piece,
        spacer_sleeve_2,
    )


def towel_bar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(rack_arm_body(f"{name}_role"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def rack_arm_body(name):
    piece = s3d.transform(rack_arm(f"{name}_piece"), y=-392.91, z=-47.62)
    return s3d.group(name, piece)


def spacer_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(28.58), 88.9, both=True)
    s3d.hole(ob, 25.4)
    return s3d.at(ob)


def rack_arm(name, width=28.58, length=814.39, height=95.25):
    bar_d = 25.4
    arm_len = 788.47
    end_len = 95.25
    end_y = 392.91
    arm_y = -7.88
    arm = s3d.at(s3d.extrude(name, s3d.circle(bar_d), arm_len, both=True), rx=90, y=arm_y)
    sleeve_outer = s3d.at(s3d.extrude("sleeve", s3d.circle(28.57), end_len, both=True), z=0, y=end_y)
    sleeve_bore = s3d.at(s3d.extrude("bore", s3d.circle(bar_d), end_len, both=True), z=0, y=end_y)
    sleeve = s3d.cut(sleeve_outer, sleeve_bore)
    s3d.join(arm, sleeve)
    return arm


def upper_mounting_plate_part(name, width=50.8, thickness=3.175, height=101.6):
    plate = s3d.extrude(name, s3d.rect(width, height, r=5), thickness, both=True)
    s3d.hole(plate, 6.35, on=(0, height / 2 - 6.35))
    return s3d.at(plate, rx=90)


def support_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.15), 660.4, both=True))


def lower_mounting_plate(name, width=50.8, thickness=3.18, height=101.6, bore_d=6.35):
    plate = s3d.extrude(name, s3d.rect(width, height, r=5.08), thickness, both=True)
    s3d.hole(plate, bore_d, on=(0, -44.45), depth=thickness)
    return s3d.at(plate, rx=90)
