import sand3d as s3d
import math


def pliers():
    fixed_plier_arm = fixed_plier_arm_body()
    moving_plier_arm = arm(fixed_plier_arm, "moving_plier_arm", x=-19.62, y=0.01, z=10.06)
    return s3d.assembly("pliers", fixed_plier_arm, moving_plier_arm, moving_plier_arm=moving_plier_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_plier_arm = s3d.at(moving_plier_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", moving_plier_arm, frame, kind="continuous")
    return moving_plier_arm


def fixed_plier_arm_body():
    arm_piece = s3d.transform(plier_arm("plier_arm_1"), x=-4.46, y=8.8, z=10.11)
    pin_piece = s3d.transform(pivot_pin("pivot_pin"), x=-19.62, y=0.01, z=7.56, rx=-90)
    grip_piece = s3d.transform(handle_grip("handle_grip_2"), x=38.08, y=13.75, z=10.11)
    return s3d.group("fixed_plier_arm", arm_piece, pin_piece, grip_piece)


def moving_plier_arm_body(name):
    cap_piece = s3d.transform(pivot_cap(f"{name}_pivot_cap"), x=0, y=0, z=1, rx=90)
    grip_piece = s3d.transform(handle_grip(f"{name}_handle_grip"), x=57.69, y=-13.74, z=-0.05, rx=180)
    arm_piece = s3d.transform(plier_arm(f"{name}_plier_arm"), x=15.15, y=-8.79, z=-0.05, rx=180)
    return s3d.group(name, cap_piece, grip_piece, arm_piece)


def plier_arm(name, length=143.51, width=33.4, thickness=8, pivot_d=22.89, bore_d=9):
    cx, cy = -15.15, -8.79
    outline = [(-71.6, -8.79), (-26.6, -8.79), (-26.6, -16.54), (-39.6, -16.54), (-71.6, -11.04)]
    jaw = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    pivot = s3d.at(s3d.extrude("pivot", s3d.circle(pivot_d), thickness / 2), x=cx, y=cy, z=-thickness / 2)
    clip = s3d.at(s3d.extrude("clip", s3d.rect(pivot_d, width / 2 - 1.2), thickness, both=True), x=cx, y=cy)
    pivot = s3d.intersect(pivot, clip)
    s3d.hole(pivot, bore_d, on=(cx, cy))
    neck = s3d.at(s3d.extrude("neck", s3d.rect(7, 8), thickness, both=True), x=-1.5, y=-4.8)
    grip = make_grip(thickness)
    jaw = s3d.join(jaw, pivot, neck, grip)
    return jaw


def make_grip(thickness):
    grip = s3d.loft(
        "grip",
        s3d.station(-2, thickness, 7, y=-5),
        s3d.station(12, thickness, 7, y=1.3),
        s3d.station(30, thickness, 7, y=9),
        s3d.station(48, thickness, 7, y=13.8),
        s3d.station(62, thickness, 7, y=14.7),
        s3d.station(68.6, thickness - 2, 5, y=13.8),
    )
    return s3d.at(grip, ry=90)


def pivot_pin(name, diameter=14, shaft_d=6, shaft_length=5, head_thickness=2, fillet_radius=2):
    shoulder = (shaft_length - head_thickness) / 2
    head = rounded_head(name, diameter, head_thickness, fillet_radius)
    head = s3d.at(head, rx=-90, y=shoulder)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, rx=90, y=-head_thickness / 2)
    return s3d.join(head, shaft)


def rounded_head(name, diameter, thickness, radius):
    rim = diameter / 2
    profile = s3d.poly(
        [
            (0, 0),
            (rim, 0),
            s3d.arc(center=(rim - radius, thickness - radius), r=radius, start=0, end=90),
            (0, thickness),
        ]
    )
    return s3d.revolve(name, profile)


def pivot_cap(name, diameter=14, length=10, shaft_d=9, bore_d=6):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), length - 2, both=True)
    shaft = s3d.at(shaft, y=-1, rx=90)
    flange = s3d.extrude("flange", s3d.circle(diameter), 2, both=True)
    flange = s3d.at(flange, y=4, rx=90)
    s3d.fillet(flange, 2, edges="bottom")
    part = s3d.join(shaft, flange)
    s3d.hole(part, bore_d, on=s3d.Frame((0, -5, 0), normal=(0, -1, 0)), depth=5)
    return part


def handle_grip(name, length=68.92, depth=25.05, diameter=10, wall=0.9, root_x=-38.11, tip_wall=3, oval=0.9):
    tip_x = root_x + length - diameter / 2
    tip_y = depth / 2 - diameter * 0.7
    grip = rounded_tube(name, grip_path(root_x, tip_x, tip_y, depth, diameter, oval), diameter, tip_x, tip_y / oval)
    inner_x = tip_x - tip_wall + wall
    inner = rounded_tube(
        "cavity", grip_path(root_x, inner_x, tip_y, depth, diameter, oval), diameter - 2 * wall, inner_x, tip_y / oval
    )
    grip = s3d.cut(grip, inner)
    grip = s3d.scale(grip, (1, oval, 1))
    return s3d.split(grip, s3d.Frame((root_x, 0, 0), normal=(1, 0, 0)), keep="above")


def grip_path(root_x, tip_x, tip_y, depth, diameter, oval):
    return s3d.spline(
        [
            (root_x - diameter, -depth / 2 / oval, 0),
            (root_x, (-depth / 2 + diameter * 0.45) / oval, 0),
            (root_x / 2, 0.5 / oval, 0),
            (0, (depth / 2 - diameter * 0.55) / oval, 0),
            (tip_x / 2, (depth / 2 - diameter * 0.45) / oval, 0),
            (tip_x, tip_y / oval, 0),
        ]
    )


def rounded_tube(name, path, diameter, x, y):
    tube = s3d.wire(name, path, diameter)
    cap = s3d.at(s3d.sphere("rounded_tip", diameter), x=x, y=y, z=-diameter / 2)
    return s3d.join(tube, cap)
