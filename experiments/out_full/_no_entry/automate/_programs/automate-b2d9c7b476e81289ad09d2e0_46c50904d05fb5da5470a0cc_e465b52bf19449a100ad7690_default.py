import math
import sand3d as s3d


def tilt_motor_mount():
    fixed_support = fixed_support_body()
    motor_carriage = carriage(fixed_support, "motor_carriage", x=6.23, y=-16.76, z=15.97, rx=-90)
    return s3d.assembly("tilt_motor_mount", fixed_support, motor_carriage, motor_carriage=motor_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    motor_carriage = s3d.at(motor_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", motor_carriage, frame, kind="continuous")
    return motor_carriage


def fixed_support_body():
    tilt_bracket_piece = s3d.transform(
        tilt_bracket("fixed_support_tilt_bracket"), x=6.23, y=-2.76, z=11.72, rx=0, ry=0, rz=0
    )
    pivot_shaft_piece = s3d.transform(
        rod("fixed_support_pivot_shaft", d=6.9, length=30), x=6.23, y=-2.76, z=15.97, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_support", tilt_bracket_piece, pivot_shaft_piece)


def motor_carriage_body(name):
    motor_pin_piece = s3d.transform(
        rod(f"{name}_motor_pin", d=1.9, length=3.5), x=0.06, y=12, z=27.75, rx=90, ry=0, rz=0
    )
    adjustment_gear_piece = s3d.transform(
        adjustment_gear(f"{name}_adjustment_gear"), x=0.06, y=12, z=32, rx=0, ry=90, rz=-0.29
    )
    motor_housing_piece = s3d.transform(
        motor_housing(f"{name}_motor_housing"), x=-0.04, y=-7, z=14, rx=90, ry=0, rz=-0.29
    )
    electric_motor_piece = s3d.transform(
        electric_motor(f"{name}_electric_motor"), x=-7.58, y=-15.96, z=14, rx=0, ry=0, rz=-0.29
    )
    return s3d.group(name, motor_pin_piece, adjustment_gear_piece, motor_housing_piece, electric_motor_piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def adjustment_gear(name, thickness=5, diameter=8, disk_length=3, scallop_d=1.6, pin_d=3, root_radius=1, scallops=6):
    shoulder = -thickness / 2 + disk_length
    tip = thickness / 2
    radius = pin_d / 2
    profile = s3d.poly(
        [
            (0, -thickness / 2),
            (diameter / 2, -thickness / 2),
            (diameter / 2, shoulder),
            (radius + root_radius, shoulder),
            s3d.arc(
                center=(radius + root_radius, shoulder + root_radius),
                r=root_radius,
                start=270,
                end=180,
            ),
            (radius, tip),
            (0, tip),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = scalloped_rim(wheel, scallop_d, diameter / 2, scallops)
    return s3d.at(wheel, ry=90)


def scalloped_rim(wheel, diameter, radius, count):
    return s3d.hole(wheel, diameter, on=s3d.ring(count, radius, start=180 / count))


def tilt_bracket(
    name,
    w=25.31,
    d=30,
    h=23.5,
    t=1,
    crown_d=15,
    bore_d=7,
    pivot_z=4.25,
    bend_r=2.5,
    slot_r=12,
    slot_w=2,
    slot_angle=80,
):
    bottom = -h / 2
    bend_z = bottom + bend_r
    bend_y = d / 2 - bend_r
    foot = s3d.extrude(name, s3d.rect(w, 2 * bend_y), t, both=True)
    foot = s3d.at(foot, z=bottom + t / 2)
    corner = bend_corner(w, bend_y, bend_z, bend_r, t)
    s3d.join(foot, corner, s3d.transform(s3d.copy(corner), mirror="y"))
    ear_profile = s3d.poly(
        [
            (-w / 2, bend_z),
            (w / 2, bend_z),
            s3d.arc(center=(0, pivot_z), r=crown_d / 2, start=10, end=170),
            (-w / 2, bend_z),
        ]
    )
    ear = s3d.at(s3d.extrude("ear", ear_profile, t, both=True), rx=90, y=(d - t) / 2)
    ear = s3d.hole(ear, bore_d, on=s3d.Frame((0, d / 2, pivot_z), (0, -1, 0)))
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    ear = adjustment_slot(ear, d / 2, pivot_z, slot_r, slot_w, slot_angle, t)
    return s3d.join(foot, ear, twin)


def bend_corner(w, y, z, r, t):
    outline = s3d.poly(
        [
            (y, z - r),
            s3d.arc(center=(y, z), r=r, start=270, end=360),
            (y + r - t, z),
            s3d.arc(center=(y, z), r=r - t, start=0, end=-90),
        ]
    )
    return s3d.extrude("bend", outline, w, both=True, on=s3d.Frame((0, 0, 0), (1, 0, 0), up=(0, 0, 1)))


def adjustment_slot(ob, y, z, r, width, angle, t):
    path = s3d.arc(center=(0, z), r=r, start=270 - angle / 2, end=270 + angle / 2)
    tool = s3d.extrude("adjustment", s3d.stroke(path, width), t * 2, both=True)
    return s3d.cut(ob, s3d.at(tool, rx=90, y=y - t / 2))


def motor_housing(
    name,
    width=20,
    depth=28,
    height=41,
    outer_d=23,
    bore_d=21,
    axis_z=9,
    support_d=8,
    support_bore=7,
    support_z=-7,
    flare_r=5,
    flare_z=1.33,
    ear_t=2,
    ear_hole=2,
):
    base_z = support_z + support_d / 2 - 0.5
    outline = s3d.poly(
        [
            (-depth / 2, base_z),
            (depth / 2, base_z),
            (depth / 2, flare_z - flare_r * 0.866),
            s3d.arc((depth / 2 + flare_r / 2, flare_z), flare_r, 240, 180),
            (outer_d / 2, axis_z),
            s3d.arc((0, axis_z), outer_d / 2, 0, 180),
            (-outer_d / 2, flare_z),
            s3d.arc((-depth / 2 - flare_r / 2, flare_z), flare_r, 0, -60),
            (-depth / 2, base_z),
        ]
    )
    body = s3d.extrude(name, outline, width, both=True)
    body = s3d.at(body, rx=90, rz=90)
    body = arch_bore(body, bore_d, axis_z)
    profile = s3d.poly(
        [
            (-width / 2, base_z),
            (width / 2, base_z),
            (width / 2, base_z - 1),
            (support_d * 0.3125, support_z - support_d * 0.39),
            s3d.arc((0, support_z), support_d / 2, -51.32, -128.68),
            (-width / 2, base_z - 1),
        ]
    )
    support = s3d.at(s3d.extrude("support", profile, depth, both=True), rx=90)
    body = s3d.join(body, support)
    body = s3d.hole(body, support_bore, on=s3d.Frame((0, depth / 2, support_z), (0, 1, 0)))
    ear_radius = ear_hole / 2 + 0.5
    ear_z = -height / 2 + ear_radius
    ear_profile = s3d.poly(
        [
            (-support_d / 2, support_z),
            (support_d / 2, support_z),
            (ear_radius, ear_z),
            s3d.arc((0, ear_z), ear_radius, 0, -180),
            (-support_d / 2, support_z),
        ]
    )
    ear = s3d.at(s3d.extrude("ear", ear_profile, ear_t, both=True), rx=90, y=(depth - ear_t) / 2)
    body = s3d.join(body, ear)
    return s3d.hole(body, ear_hole, on=s3d.Frame((0, depth / 2, ear_z), (0, 1, 0)))


def arch_bore(body, diameter, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, z), (1, 0, 0)))


def electric_motor(name, body_d=21, body_l=21, shaft_d=1, shaft_l=10, step_d=4, step_l=2, collar_d=18, collar_l=2):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), x=7, ry=90)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), x=-12.5, ry=90)
    step = s3d.at(s3d.extrude("step", s3d.circle(step_d), step_l, both=True), x=-6.5, ry=90)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), x=-4.5, ry=90)
    s3d.join(body, shaft, step, collar)
    return body
