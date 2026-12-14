import sand3d as s3d
import math


def swing_bolt_latch():
    fixed_mount = fixed_mount_body()
    retaining_nut = nut(fixed_mount, "retaining_nut", x=-11.73, y=-9.19, z=79.8, rx=-85.15, ry=-1.01, rz=9.82)
    latch_mechanism = swing_latch(
        fixed_mount, "latch_mechanism", x=-13.45, y=0.63, z=80.64, rx=-85.15, ry=-1.01, rz=9.82
    )
    return s3d.assembly("swing_bolt_latch", fixed_mount, retaining_nut, latch_mechanism)


def nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    retaining_nut = s3d.at(retaining_nut_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", retaining_nut, frame, kind="continuous")
    return retaining_nut


def swing_latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    latch_mechanism = s3d.at(latch_mechanism_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", latch_mechanism, frame, kind="continuous")
    return s3d.assembly(name, latch_mechanism, pivot_bolt=latch_mechanism, swing_arm=latch_mechanism)


def fixed_mount_body():
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=16.97, y=0.83, z=80.75, rx=4.85, ry=-1.01, rz=9.82
    )
    return s3d.group("fixed_mount", mounting_plate_piece)


def retaining_nut_body(name):
    piece = s3d.transform(hex_nut(f"{name}_piece"), z=-5, rx=90)
    return s3d.group(name, piece)


def latch_mechanism_body(name):
    bolt = s3d.transform(pivot_bolt(f"{name}_pivot_bolt"), rx=90, rz=116)
    arm = s3d.transform(swing_arm(f"{name}_swing_arm"), x=-13.15, y=26.96, z=5, rx=90, rz=116)
    return s3d.group(name, bolt, arm)


def hex_nut(name, across_corners=34.64, thickness=10, bore_d=20):
    blank = s3d.at(s3d.extrude(name, s3d.polygon(6, across_corners), thickness), rx=90, y=thickness / 2, z=15)
    s3d.hole(blank, bore_d, on=s3d.Frame((0, 0, 15), normal=(0, 1, 0)))
    return s3d.transform(blank, z=-15)


def mounting_plate(name, w=100, t=10, h=40, bore_d=20, bore_x=-30):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, y=0, z=0, rx=90))
    return plate


def pivot_bolt(name, shaft_d=20, shaft_l=30, head_d=34.64, head_t=10, key_tip=11.8, key_w=5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-head_t / 2)
    head = s3d.at(s3d.extrude("head", s3d.polygon(6, head_d), head_t, both=True), rx=90, y=shaft_l / 2)
    key = integral_key(key_tip, key_w, head_t)
    return s3d.join(shaft, head, key)


def integral_key(reach, width, length):
    return s3d.at(s3d.extrude("key", s3d.rect(reach, length), width, both=True), x=reach / 2, y=length / 2)


def swing_arm(name, length=100, thickness=10, height=40, bore_d=20):
    radius = height / 2
    end_x = length / 2 - radius
    outline = s3d.poly(
        [
            (-length / 2, -radius),
            (end_x, -radius),
            s3d.arc(center=(end_x, 0), r=radius, start=270, end=450),
            (end_x, radius),
            (-length / 2, radius),
        ]
    )
    arm = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(arm, bore_d, on=(-length * 0.3, 0))
    return s3d.at(arm, rx=90)
