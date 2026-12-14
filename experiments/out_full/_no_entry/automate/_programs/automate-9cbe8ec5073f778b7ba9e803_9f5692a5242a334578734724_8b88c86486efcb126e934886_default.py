import sand3d as s3d
import math


def sign_mount():
    part_e = part_e_body()
    upper_support_rod = sign_support(part_e, "upper_support_rod", x=-48.1, y=17.63, z=174.97, ry=-90)
    lower_support_rod = sign_support(part_e, "lower_support_rod", x=-53, y=17.63, z=33.97, ry=-90, range=(-106.1, 0))
    return s3d.assembly("sign_mount", part_e, upper_support_rod, lower_support_rod)


def sign_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-101.2, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_rod = s3d.at(support_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", support_rod, frame, kind="prismatic", range=range)
    return support_rod


def part_e_body():
    mounting_knob_1 = s3d.transform(mounting_knob("mounting_knob_1"), x=-76.93, y=-4.1, z=50.45)
    left_rod_clamp_1 = s3d.transform(left_rod_clamp("left_rod_clamp_1"), x=165.76, y=24.38, z=174.97)
    right_rod_clamp_1 = s3d.transform(right_rod_clamp("right_rod_clamp_1"), x=165.76, y=8.88, z=33.97)
    right_rod_clamp_2 = s3d.transform(right_rod_clamp("right_rod_clamp_2"), x=-11.93, y=8.88, z=33.97)
    left_rod_clamp_2 = s3d.transform(left_rod_clamp("left_rod_clamp_2"), x=-11.93, y=8.88, z=174.97, rx=180)
    left_rod_clamp_3 = s3d.transform(left_rod_clamp("left_rod_clamp_3"), x=-11.93, y=24.38, z=33.97)
    right_rod_clamp_3 = s3d.transform(right_rod_clamp("right_rod_clamp_3"), x=165.76, y=8.88, z=174.97)
    mounting_knob_2 = s3d.transform(mounting_knob("mounting_knob_2"), x=83.07, y=-4.1, z=160.45)
    right_rod_clamp_4 = s3d.transform(right_rod_clamp("right_rod_clamp_4"), x=-11.93, y=24.38, z=174.97, rx=180)
    mounting_knob_3 = s3d.transform(mounting_knob("mounting_knob_3"), x=-76.93, y=-4.1, z=160.45)
    mounting_knob_4 = s3d.transform(mounting_knob("mounting_knob_4"), x=83.07, y=-4.1, z=50.45)
    left_rod_clamp_4 = s3d.transform(left_rod_clamp("left_rod_clamp_4"), x=165.76, y=24.38, z=33.97)
    sign_panel_piece = s3d.transform(sign_panel("sign_panel"), x=83.07, y=-1.37, z=117.47)
    mounting_knob_5 = s3d.transform(mounting_knob("mounting_knob_5"), x=243.07, y=-4.1, z=160.45)
    mounting_knob_6 = s3d.transform(mounting_knob("mounting_knob_6"), x=243.07, y=-4.1, z=50.45)
    return s3d.group(
        "part_e",
        mounting_knob_1,
        left_rod_clamp_1,
        right_rod_clamp_1,
        right_rod_clamp_2,
        left_rod_clamp_2,
        left_rod_clamp_3,
        right_rod_clamp_3,
        mounting_knob_2,
        right_rod_clamp_4,
        mounting_knob_3,
        mounting_knob_4,
        left_rod_clamp_4,
        sign_panel_piece,
        mounting_knob_5,
        mounting_knob_6,
    )


def support_rod_body(name):
    support_rod_piece = s3d.transform(support_rod(f"{name}_piece"), rx=90)
    return s3d.group(name, support_rod_piece)


def mounting_knob(
    name,
    body_d=60,
    body_l=23.33,
    flange_d=64.76,
    flange_l=5.24,
    stem_d=12.95,
    stem_l=7.14,
    tip_d=8.57,
    shift=-0.48,
    back=-28.33,
    recess_d=55.24,
    recess_depth=4.76,
    hex_d=14.28,
    hex_l=6.67,
    neck_d=12,
    neck_l=1.9,
    collar_l=5.6,
    taper_l=3.45,
    pin_l=1.43,
    end_d=4.76,
    end_l=1.9,
):
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_l), z=back)
    rear_recess(flange, recess_d, recess_depth)
    body_start = back + flange_l
    body = s3d.at(s3d.cylinder("body", body_d, body_l), z=body_start)
    stem_start = body_start + body_l
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), z=stem_start)
    hex_start = stem_start + stem_l
    flats = s3d.at(s3d.extrude("flats", s3d.polygon(6, hex_d), hex_l), z=hex_start)
    neck_start = hex_start + hex_l
    neck = s3d.at(s3d.cylinder("neck", neck_d, neck_l), z=neck_start)
    collar_start = neck_start + neck_l
    collar = s3d.at(s3d.cylinder("collar", stem_d, collar_l), z=collar_start)
    nose_start = collar_start + collar_l
    nose = s3d.at(s3d.cone("nose", stem_d, taper_l, d2=tip_d), z=nose_start)
    pin_start = nose_start + taper_l
    pin = s3d.at(s3d.cylinder("pin", tip_d, pin_l), z=pin_start)
    end = s3d.at(s3d.cylinder("end", end_d, end_l), z=pin_start + pin_l)
    knob = s3d.join(flange, body, stem, flats, neck, collar, nose, pin, end)
    return s3d.at(knob, rx=-90, y=back, z=shift)


def rear_recess(ob, diameter, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.bbox(ob, "-Z"))


def left_rod_clamp(
    name,
    width=30,
    depth=15.5,
    height=41,
    corner_radius=4,
    bore_d=7,
    counterbore_d=12,
    counterbore_depth=8,
    hole_pitch=26,
    rod_d=18,
    rod_offset=1,
):
    body = s3d.extrude(name, s3d.rect(width, height, r=corner_radius), depth, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    body = saddle(body, width, depth, rod_d, rod_offset)
    body = fixing_holes(body, depth, bore_d, counterbore_d, counterbore_depth, hole_pitch)
    return body


def saddle(body, width, depth, diameter, offset):
    return s3d.hole(body, diameter, depth=width, on=s3d.Frame((width / 2, -depth / 2 - offset, 0), normal=(1, 0, 0)))


def fixing_holes(body, depth, diameter, counter_d, counter_depth, pitch):
    face = s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0))
    return s3d.hole(body, diameter, cbore=(counter_d, counter_depth), on=s3d.grid(1, 2, 0, pitch, on=face))


def right_rod_clamp(
    name,
    w=30,
    d=15.5,
    h=41,
    corner=4,
    bore=7,
    counterbore=12,
    pitch_radius=13,
    counter_depth=8,
    saddle_d=18,
    saddle_y=8.75,
):
    body = s3d.extrude(name, s3d.rect(w, h, r=corner), d, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    body = saddle_cut(body, saddle_d, saddle_y, w)
    body = mounting_bores(body, bore, counterbore, counter_depth, pitch_radius, d)
    return body


def saddle_cut(body, diameter, y, width):
    return s3d.hole(body, diameter, on=s3d.Frame(origin=(width / 2, y, 0), normal=(1, 0, 0)))


def mounting_bores(body, diameter, cbore_d, cbore_depth, radius, depth):
    frames = s3d.ring(2, radius, start=90, on=s3d.Frame(origin=(0, -depth / 2, 0), normal=(0, -1, 0)))
    return s3d.hole(body, diameter, cbore=(cbore_d, cbore_depth), on=frames)


def support_rod(name):
    ob = s3d.extrude(name, s3d.circle(18.0), 550.0, both=True)
    s3d.hole(ob, 13.0)
    return s3d.at(ob, rx=90)


def sign_panel(name, w=490, t=5, h=235):
    panel = s3d.extrude(name, s3d.rect(w, h, r=t * 1.5), t, both=True)
    s3d.hole(panel, 10, on=s3d.grid(3, 2, 82, 112))
    upper = s3d.at(
        s3d.extrude("upper lettering", s3d.text("Lowering Dumping 3rd function A", 21), t + 2, both=True), y=77
    )
    lower = s3d.at(
        s3d.extrude("lower lettering", s3d.text("Lifting Scooping 3rd function B", 21), t + 2, both=True), y=0
    )
    s3d.cut(panel, upper, lower)
    return s3d.at(panel, rx=90)
