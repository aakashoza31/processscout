import math
import sand3d as s3d


def kinetic_desk_toy():
    base_structure = base_structure_body()
    rotating_spindle = spinning_spindle(base_structure, "rotating_spindle", z=6.3)
    ball_carrier = carrier(rotating_spindle, "ball_carrier", z=107.5, rx=180)
    return s3d.assembly("kinetic_desk_toy", base_structure, rotating_spindle, ball_carrier)


def spinning_spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(rotating_spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ball_knob = s3d.at(ball_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", ball_knob, frame, kind="continuous")
    return ball_knob


def base_structure_body():
    pointed_rod_1 = s3d.transform(pointed_rod("pointed_rod_1"), x=15.33, y=33.99, z=75.8, rz=-21.3)
    flanged_post_piece = s3d.transform(flanged_post("flanged_post"), z=10, rz=-21.3)
    base_plate_piece = s3d.transform(base_plate("base_plate"), z=3.15, rz=-21.3)
    pointed_rod_2 = s3d.transform(pointed_rod("pointed_rod_2"), x=28, y=26.43, z=75.8, rz=-21.3)
    upright_panel_piece = s3d.transform(upright_panel("upright_panel"), x=13.36, y=-39.11, z=78.3, rz=27.65)
    slotted_rotor_piece = s3d.transform(slotted_rotor("slotted_rotor"), z=83.3, rz=-65.4)
    return s3d.group(
        "base_structure",
        pointed_rod_1,
        flanged_post_piece,
        base_plate_piece,
        pointed_rod_2,
        upright_panel_piece,
        slotted_rotor_piece,
    )


def rotating_spindle_body(name):
    piece = s3d.transform(spindle(f"{name}_piece"), z=50)
    return s3d.group(name, piece)


def ball_carrier_body(name):
    piece = s3d.transform(ball_knob(f"{name}_piece"), z=-0.05, rx=180, rz=90)
    return s3d.group(name, piece)


def ball_knob(name, diameter=30, bore_d=3.5, bore_length=14.9):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2 - 0.05)
    bore_frame = s3d.Frame((0, 0, -diameter / 2 - 0.05), normal=(0, 0, -1))
    s3d.hole(ball, bore_d, depth=bore_length, on=bore_frame)
    return ball


def pointed_rod(name, length=145, shaft_d=5, across=7):
    shank_len = length - 10
    shank = s3d.at(s3d.extrude("shank", s3d.polygon(6, across), shank_len, both=True), z=-5)
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, 5, d2=2), z=62.5)
    point = s3d.at(s3d.cone("point", 1.5, 5, d2=0.5), z=67.5)
    rod = s3d.join(shank, shoulder, point)
    return rod


def flanged_post(name, shaft_d=4, height=20, flange_d=7.6, flange_h=0.5, tip_d=3, socket_depth=1.5):
    bottom = -height / 2
    shoulder = bottom + flange_h
    taper_h = (flange_d - shaft_d) / 2
    tip_h = (shaft_d - tip_d) / 2
    post = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (flange_d / 2, bottom),
                (flange_d / 2, shoulder),
                (shaft_d / 2, shoulder + taper_h),
                (shaft_d / 2, height / 2 - tip_h),
                (tip_d / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    return hex_socket(post, shaft_d, socket_depth)


def hex_socket(post, across_flats, depth):
    profile = s3d.polygon(6, across_flats / math.cos(math.radians(30)))
    return s3d.pocket(post, profile, depth=depth, on=s3d.bbox(post, "-Z").turn(rz=90))


def spindle(name, body_d=9.52, body_l=75, middle_d=6, middle_l=17.5, tip_d=4, tip_l=7.5, bore_d=4.5, bore_l=20):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), z=-12.5)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(middle_d), middle_l, both=True), z=33.75)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), z=46.25)
    part = s3d.join(body, middle, tip)
    bore = s3d.at(s3d.extrude("drill", s3d.circle(bore_d), bore_l, both=True), z=-40)
    point = s3d.at(s3d.cone("point", bore_d, 1.35), z=-29.32)
    return s3d.cut(part, bore, point)


def base_plate(name, w=125, d=125, t=6.3):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), z=-t / 2)
    recess = s3d.at(s3d.extrude("recess", s3d.rect(w - 25, d - 25, r=8), t / 2), z=t / 2 - 3)
    s3d.cut(plate, recess)
    boss = s3d.at(s3d.cylinder("boss", 30, t / 2), z=t / 2 - 3)
    s3d.join(plate, boss)
    s3d.hole(plate, 4.5, csk=(9.5, 90))
    return plate


def upright_panel(name):
    return s3d.extrude(name, s3d.rect(2.0, 25.0), 150.0, both=True)


def slotted_rotor(name, outer_d=125, t=4, slot_d=15, slot_r=40, bore_d=6.5):
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    s3d.hole(plate, bore_d)
    radial_tool = s3d.extrude("radial_slot", s3d.slot(60, slot_d), t + 2, both=True)
    radial_tools = s3d.at(radial_tool, on=s3d.ring(2, 50))
    s3d.cut(plate, radial_tools)
    arc_path = s3d.arc(r=slot_r, start=35, end=145)
    arc_band = s3d.stroke(arc_path, slot_d)
    arc_tool = s3d.extrude("arc_slot", arc_band, t + 2, both=True)
    arc_tools = s3d.at(arc_tool, on=s3d.ring(2, 0, start=0, angle=180))
    s3d.cut(plate, arc_tools)
    return plate
