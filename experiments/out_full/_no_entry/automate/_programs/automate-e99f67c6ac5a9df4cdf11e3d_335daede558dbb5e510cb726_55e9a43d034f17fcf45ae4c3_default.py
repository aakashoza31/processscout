import sand3d as s3d
import math


def lever_press():
    part_b = part_b_body()
    lever = crank_arm(part_b, "lever", x=3.17, y=-31.51, z=68.86, rx=-90, ry=57.43, rz=-90)
    sliding_rod = rod(part_b, "sliding_rod", x=-40.34, y=20.78, z=119.19, ry=90)
    return s3d.assembly("lever_press", part_b, lever, sliding_rod)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(
        lever_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-4.1, 2.2))
    return sliding_rod


def part_b_body():
    support_bracket_1 = s3d.transform(support_bracket("support_bracket_1"), x=-41.28, y=-9.19, z=63.58, rx=-90)
    back_plate_piece = s3d.transform(back_plate("back_plate"), x=-0.01, y=-44.95, z=88.93)
    support_bracket_2 = s3d.transform(support_bracket("support_bracket_2"), x=41.27, y=-9.19, z=63.58, rx=-90)
    cross_rod_2 = s3d.transform(cross_rod("cross_rod_2"), x=3.17, y=-31.51, z=68.86, rz=90)
    return s3d.group("part_b_body", support_bracket_1, back_plate_piece, support_bracket_2, cross_rod_2)


def lever_body(name):
    lever_piece = s3d.transform(lever_arm(f"{name}_piece"), x=-63.5, y=-0.39, z=-6.35, rx=-90)
    return s3d.group(name, lever_piece)


def sliding_rod_body(name):
    sliding_rod_piece = s3d.transform(cross_rod(f"{name}_piece"), x=0, y=0, z=41.28, rx=90)
    return s3d.group(name, sliding_rod_piece)


def support_bracket(name, t=6.35, h=84.22, w=127.11):
    outline = s3d.poly([(h / 2, -w / 2), (-h / 2, -w / 2), (h / 2, w / 2)])
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), ry=90)
    s3d.hole(plate, 8.85, on=s3d.Frame((0, -5.28, -22.32), normal=(1, 0, 0)))
    s3d.hole(plate, 9.09, on=s3d.Frame((0, -56.08, -15.77), normal=(1, 0, 0)))
    s3d.hole(plate, 9.92, on=s3d.Frame((0, -56.18, 9.63), normal=(1, 0, 0)))
    s3d.hole(plate, 9.23, on=s3d.Frame((0, -55.61, 29.97), normal=(1, 0, 0)))
    return plate


def back_plate(name):
    return s3d.extrude(name, s3d.rect(76.2, 12.7), 177.8, both=True)


def lever_arm(name, length=152.4, width=12.7, height=19.05, notch_w=19.05, notch_depth=8.636, bore_d=6.4):
    half = length / 2
    half_h = height / 2
    left_inner = -half + width
    right_inner = left_inner + notch_w
    shoulder = half_h - notch_depth
    profile = s3d.poly(
        [
            (-half, -half_h),
            (half, -half_h),
            (half, half_h),
            (right_inner, half_h),
            (right_inner, shoulder),
            (left_inner, shoulder),
            (left_inner, half_h),
            (-half, half_h),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    s3d.hole(arm, bore_d, on=s3d.Frame((length / 2 - width, 0, 0.39), normal=(0, 1, 0)))
    return arm


def cross_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 82.55, both=True), rx=90)
