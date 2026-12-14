import sand3d as s3d
import math


def linear_actuator():
    fixed_housing = fixed_housing_body()
    moving_carriage = carriage(fixed_housing, "moving_carriage", x=-0.01, y=5.23, z=13.52, rx=90)
    actuator_plunger = plunger(moving_carriage, "actuator_plunger", z=13.04)
    return s3d.assembly("linear_actuator", fixed_housing, moving_carriage, actuator_plunger)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-4.5, 0))
    return moving_carriage


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    actuator_plunger = s3d.at(actuator_plunger_body(name), on=frame)
    s3d.joint(f"{name}_slide", actuator_plunger, frame, kind="prismatic", range=(-0.5, 0))
    return actuator_plunger


def fixed_housing_body():
    part = s3d.transform(part_c("fixed_housing_part"), x=-0.01, y=5.98, z=13.52)
    return s3d.group("fixed_housing", part)


def moving_carriage_body(name):
    slider_plate_piece = s3d.transform(slider_plate(f"{name}_slider_plate"), x=0, y=0, z=1.25, rx=-90)
    guide_pin_1 = s3d.transform(guide_pin(f"{name}_guide_pin_1"), x=6, y=0, z=6, rx=90)
    guide_pin_2 = s3d.transform(guide_pin(f"{name}_guide_pin_2"), x=-6, y=0, z=6, rx=90)
    return s3d.group(name, slider_plate_piece, guide_pin_1, guide_pin_2)


def actuator_plunger_body(name):
    piece = s3d.transform(drive_piston(f"{name}_piece"), x=0, y=0, z=-5.25, rx=-90)
    return s3d.group(name, piece)


def slider_plate(
    name,
    w=24,
    d=6.5,
    h=16,
    corner_r=3,
    boss_d=8,
    bore_d=4.9,
    side_d=2.9,
    relief_d=20.2,
    relief_h=8.8,
    screw_d=2.1,
    relief_depth=2,
):
    thickness = d - relief_depth
    front = d / 2 - relief_depth
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner_r), thickness, both=True)
    plate = s3d.at(plate, rx=90, y=-relief_depth / 2)
    plate = rear_relief(plate, relief_d, relief_h, relief_depth, d, screw_d)
    boss = s3d.extrude("boss", s3d.circle(boss_d), relief_depth, both=True)
    boss = s3d.at(boss, rx=90, y=d / 2 - relief_depth / 2)
    plate = s3d.join(plate, boss)
    plate = s3d.hole(plate, bore_d, depth=thickness, on=s3d.Frame((0, d / 2, 0), normal=(0, 1, 0)))
    plate = side_bores(plate, side_d, w / 2, front, thickness - relief_depth)
    return plate


def rear_relief(plate, diameter, height, depth, total_depth, screw_d):
    tool = s3d.extrude("relief", s3d.circle(diameter), depth, both=True)
    clip = s3d.extrude("clip", s3d.rect(diameter, height), depth, both=True)
    tool = s3d.intersect(tool, clip)
    tool = s3d.at(tool, rx=90, y=-total_depth / 2 + depth / 2)
    plate = s3d.cut(plate, tool)
    pitch = (diameter**2 - height**2) ** 0.5
    rear = s3d.Frame((0, -total_depth / 2, 0), normal=(0, -1, 0))
    return s3d.hole(plate, screw_d, depth=depth, on=s3d.grid(2, 2, pitch, height, on=rear))


def side_bores(plate, diameter, pitch, front, depth):
    face = s3d.Frame((0, front, 0), normal=(0, 1, 0))
    return s3d.hole(plate, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=face))


def drive_piston(
    name,
    w=20,
    d=18.5,
    h=8.6,
    flange_t=2.5,
    flange_y=4,
    bore_d=3,
    bore_pitch=12,
    stem_d=4.9,
    stem_l=6,
    pin_d=1.9,
    pin_l=4.5,
    boss_d=4.8,
    boss_l=3,
    nib_d=0.3,
):
    flange = s3d.extrude(name, s3d.circle(w), flange_t, both=True)
    clip = s3d.extrude("flange limits", s3d.rect(w, h), flange_t, both=True)
    flange = s3d.intersect(flange, clip)
    flange = s3d.at(flange, rx=90, y=flange_y)
    flange = flange_bores(flange, bore_d, bore_pitch, flange_y + flange_t / 2)
    shoulder_y = flange_y - flange_t / 2
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), rx=90, y=shoulder_y)
    cone_l = (stem_d - pin_d) / 2
    taper = s3d.at(s3d.cone("taper", stem_d, cone_l, d2=pin_d), rx=90, y=shoulder_y - stem_l)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_l), rx=90, y=shoulder_y - stem_l - cone_l)
    boss_end = flange_y + flange_t / 2 + boss_l
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_l), rx=90, y=boss_end)
    nib = s3d.at(s3d.cylinder("nib", nib_d, d / 2 - boss_end), rx=90, y=d / 2)
    return s3d.join(flange, stem, taper, pin, boss, nib)


def flange_bores(ob, diameter, pitch, face_y):
    frame = s3d.Frame((0, face_y, 0), normal=(0, 1, 0))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def part_c(
    name,
    diameter=47,
    h=27,
    t=8.5,
    web=1.5,
    window_w=24.2,
    window_h=16.2,
    corner=3,
    side_w=9,
    side_h=13,
    side_pitch=17,
    recess_r=5,
    recess_d=12,
    lip=1,
    lip_y=0.95,
    groove_w=0.6,
    groove_depth=0.2,
    pilot_d=3,
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), t, both=True), rx=90, y=-web)
    clip = s3d.at(s3d.extrude("clip", s3d.rect(diameter, t), h, both=True), y=-web)
    plate = s3d.intersect(plate, clip)
    plate = rear_window(plate, window_w, window_h, corner, t, web, h)
    plate = side_windows(plate, side_w, side_h, corner, t, web, side_pitch)
    plate = s3d.hole(plate, 8.05, on=s3d.Frame((0, t / 2 - web, 0), (0, 1, 0)))
    plate = s3d.hole(
        plate, pilot_d, on=s3d.Frame((side_pitch - side_w / 2 + pilot_d / 2, -web - t / 2, 0), (0, -1, 0)), depth=lip
    )
    plate = front_recess(plate, recess_d, recess_r, web / 2)
    plate = edge_steps(plate, diameter, h, t, web, lip, lip_y, groove_w, groove_depth)
    return plate


def rear_window(ob, w, h, r, t, web, total_h):
    depth = t / 2 + web / 2
    tool = s3d.at(s3d.extrude("rear_window", s3d.rect(w, h, r=r), depth), rx=-90, y=-web - t / 2)
    relief = s3d.at(s3d.extrude("rear_relief", s3d.rect(w, total_h), 2), rx=-90, y=-web - t / 2)
    return s3d.cut(ob, tool, relief)


def side_windows(ob, w, h, r, t, web, pitch):
    tool = s3d.extrude("side_window", s3d.rect(w, h, r=r), t - 1, both=True)
    tool = s3d.at(tool, rx=90, x=-pitch, y=-web + 0.5)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    ob = s3d.cut(ob, tool, twin)
    notch = s3d.at(s3d.extrude("opening", s3d.rect(w, 4), t - 1, both=True), rx=90, x=-pitch - w / 2, y=-web + 0.5)
    return s3d.cut(ob, notch)


def front_recess(ob, d, r, web_face):
    profile = s3d.poly(
        [
            (0, web_face),
            (d / 2, web_face),
            s3d.arc(center=(d / 2, web_face + r), r=r, start=270, end=360),
            (0, web_face + r),
        ]
    )
    tool = s3d.at(s3d.revolve("recess", profile), rx=-90)
    return s3d.cut(ob, tool)


def edge_steps(ob, w, h, t, web, lip, lip_y, groove_w, groove_depth):
    back = -web - t / 2
    tool = s3d.at(s3d.extrude("lip_step", s3d.rect(w, lip_y - back), lip), y=(lip_y + back) / 2, z=h / 2 - lip)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    groove = s3d.at(s3d.extrude("groove", s3d.rect(w, groove_w), groove_depth), y=-web, z=h / 2 - lip - groove_depth)
    image = s3d.transform(s3d.copy(groove), mirror="z")
    return s3d.cut(ob, tool, twin, groove, image)


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.9), 12.0, both=True), rx=90)
