import sand3d as s3d
import math


def hand_pump():
    cylinder_housing = cylinder_housing_body()
    plunger_carriage = plunger(cylinder_housing, "plunger_carriage", x=-0.01, y=0.49, z=18.28)
    pivot_assembly = pivot(cylinder_housing, "pivot_assembly", x=-0.01, y=0.49, z=86.29, rx=-90, ry=25.86, rz=90)
    handle_assembly = pump_lever(plunger_carriage, "handle_assembly", z=-7.77, rx=-90, ry=-51.23, rz=90)
    return s3d.assembly("hand_pump", cylinder_housing, plunger_carriage, pivot_assembly, handle_assembly)


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger_carriage = s3d.at(plunger_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", plunger_carriage, frame, kind="prismatic", range=(0, 28.2))
    return plunger_carriage


def pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_assembly = s3d.at(pivot_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivot_assembly, frame, kind="continuous")
    return pivot_assembly


def pump_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_assembly = s3d.at(handle_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", handle_assembly, frame, kind="continuous")
    return handle_assembly


def cylinder_housing_body():
    pump_cylinder_piece = pump_cylinder("pump_cylinder_piece")
    s3d.transform(pump_cylinder_piece, x=-0.01, y=0.49, z=58.59)
    return s3d.group("cylinder_housing", pump_cylinder_piece)


def plunger_carriage_body(name):
    plunger_carriage_piece = plunger_rod(f"{name}_piece")
    s3d.transform(plunger_carriage_piece, z=16.76, rx=180)
    return s3d.group(name, plunger_carriage_piece)


def pivot_assembly_body(name):
    pivot_assembly_piece = rod(f"{name}_piece", d=6.35, length=12.7)
    s3d.transform(pivot_assembly_piece, ry=90)
    return s3d.group(name, pivot_assembly_piece)


def handle_assembly_body(name):
    handle_assembly_hinge_pin = rod(f"{name}_hinge_pin", d=2.29, length=3.81)
    s3d.transform(handle_assembly_hinge_pin, ry=90)
    handle_assembly_pump_handle = pump_handle(f"{name}_pump_handle")
    s3d.transform(handle_assembly_pump_handle, x=-5.69, y=-1.42, z=-2.16, rx=0, ry=90, rz=-90)
    return s3d.group(name, handle_assembly_hinge_pin, handle_assembly_pump_handle)


def plunger_rod(name, shaft_d=7.62, shaft_l=48.26, eye_d=5.08, eye_t=2.19, bore_d=2.29):
    stem = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=-2.16)
    eye_center = 23.75
    eye = s3d.at(s3d.box("eye", eye_t, eye_d, eye_d * 0.7), z=eye_center - eye_d * 0.35)
    cap = s3d.at(s3d.cylinder("eye_cap", eye_d, eye_t), ry=90, z=eye_center)
    s3d.join(stem, eye, cap)
    s3d.hole(stem, bore_d, on=s3d.local(stem, 0, 0, eye_center, ry=90))
    return stem


def pump_cylinder(
    name,
    body_d=19.96,
    body_l=51.42,
    total_h=61.84,
    axial_bore=7.62,
    axial_l=48.26,
    lug_t=6.32,
    cross_bore=5.08,
    cross_z=27.7,
    shoulder_z=26.52,
    lip_y=5.45,
    lip_outer=6.84,
    lug_base=16.54,
    lug_top=4.60,
    shoulder_y=5.67,
    neck_y=3.83,
    ramp_z=28.17,
    lip_top=30.16,
    lip_bottom=24.49,
):
    bottom = -total_h / 2
    deck = bottom + body_l
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), z=bottom + body_l / 2)
    drill_axial(body, axial_bore, axial_l, bottom)
    lug = make_lug(
        lug_t,
        deck,
        total_h / 2,
        shoulder_z,
        lip_y,
        lip_outer,
        lug_base,
        lug_top,
        shoulder_y,
        neck_y,
        ramp_z,
        lip_top,
        lip_bottom,
    )
    s3d.join(body, lug)
    s3d.hole(body, cross_bore, on=s3d.Frame((lug_t / 2, 0, cross_z), normal=(1, 0, 0)))
    return body


def pivot_pin(name):
    return rod(name, d=6.35, length=12.7)


def hinge_pin(name):
    return rod(name, d=2.29, length=3.81)


def drill_axial(body, diameter, depth, bottom):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))


def make_lug(
    thickness,
    deck,
    top,
    shoulder,
    lip_y,
    lip_outer,
    base_width,
    top_width,
    shoulder_y,
    neck_y,
    ramp_z,
    lip_top,
    lip_bottom,
):
    profile = s3d.poly(
        [
            (-base_width / 2, deck),
            (-shoulder_y, shoulder),
            (-neck_y, shoulder),
            (-top_width / 2, top),
            (top_width / 2, top),
            (lip_y, ramp_z),
            (lip_y, lip_top),
            (lip_outer, lip_top),
            (lip_outer, lip_bottom),
            (base_width / 2, deck),
        ]
    )
    return s3d.at(s3d.extrude("lug", profile, thickness, both=True), rx=90, rz=90)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def pump_handle(name, thickness=0.508, length=13.67, height=5.135, end_d=2.29):
    radius = end_d / 2
    end_y = length / 2 - radius
    end_z = -height / 2 + radius
    bend_y = -2.61
    profile = s3d.poly(
        [
            (-length / 2, 1.53),
            (-5.39, height / 2),
            (bend_y, -height / 2 + end_d),
            (end_y, -height / 2 + end_d),
            s3d.arc(center=(end_y, end_z), r=radius, start=90, end=-90),
            (bend_y, -height / 2),
            (-4.19, -2.065),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90, rz=90)
