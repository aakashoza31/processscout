import sand3d as s3d


def c_clamp():
    screw_group = screw_group_body()
    part_d_body = clamp(screw_group, "part_d_body", x=-24.67, y=-54.54, z=10.5, ry=90)
    return s3d.assembly("c_clamp", screw_group, part_d_body, part_d_body=part_d_body)


def clamp(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_d_body, frame, kind="prismatic", range=(0, 82.5))
    s3d.joint(f"{name}_spin", part_d_body, frame, kind="continuous")
    return s3d.assembly(name, part_d_body, part_d_body=part_d_body)


def screw_group_body():
    thrust = s3d.transform(thrust_cup("screw_group_thrust_cup"), x=-37.42, y=-54.54, z=10.5, ry=90)
    screw = s3d.transform(clamp_screw("screw_group_clamp_screw"), x=50.33, y=-54.15, z=10.66, rz=-90)
    pad = s3d.transform(swivel_pad("screw_group_swivel_pad"), x=-35.17, y=-54.54, z=10.5, ry=-90)
    bar = s3d.transform(tommy_bar("screw_group_tommy_bar"), x=130.33, y=-44.15, z=10.67, rx=90)
    return s3d.group("screw_group", thrust, screw, pad, bar)


def part_d_body_body(name):
    fixed = s3d.transform(fixed_jaw_plate(f"{name}_fixed_jaw_plate"), x=0, y=5.45, z=-69.45, rx=90, rz=90)
    part = s3d.transform(part_d(f"{name}_part_d"), x=0, y=64.95, z=-16.59, ry=-90)
    moving = s3d.transform(moving_jaw_plate(f"{name}_moving_jaw_plate"), x=0, y=5.45, z=-69.2, ry=-90)
    return s3d.group(name, fixed, part, moving)


def thrust_cup(name, d=10.5, h=1.5, bore=9.5):
    cup = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(cup, bore, depth=h - 0.5, on=(0, 0))
    return cup


def clamp_screw(name, length=170.44, shaft_d=8, eye_w=20.44, eye_h=10.15, eye_len=10):
    shaft_len = length - eye_len
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True)
    shaft = s3d.at(shaft, rx=90, y=-eye_len / 2)
    eye = s3d.extrude("eye", s3d.ellipse(eye_w, eye_h), eye_len, both=True)
    eye = s3d.at(eye, rx=90, y=length / 2 - eye_len / 2)
    eye = s3d.hole(eye, 5, depth=20, on=s3d.Frame((0, length / 2 - eye_len / 2, 0), normal=(1, 0, 0)))
    return s3d.join(shaft, eye)


def fixed_jaw_plate(name):
    return s3d.extrude(name, s3d.rect(30.0, 1.0), 20.0, both=True)


def part_d(
    name,
    w=188.54,
    d=149.89,
    t=20,
    bore_d=7.5,
    inner_left=-53.36,
    inner_right=66.78,
    bridge_y=25.05,
    pin_y=-64.95,
    relief=2,
    rim=5.14,
):
    left_tip = (inner_left, -d / 2)
    rim_stations = [
        left_tip,
        (-78, -20),
        (-89, 18),
        (-88, 39),
        (-73, 55),
        (-35, 64),
        (15, 70.73),
        (48, 67),
        (76, 54),
        (88, 38),
        (91, 8),
        (92.63, -27),
        (inner_right + t, -55),
    ]
    outline = s3d.poly(
        [
            left_tip,
            s3d.spline(rim_stations),
            (inner_right + t, pin_y),
            (inner_right, pin_y),
            (inner_right, bridge_y),
            (inner_left, bridge_y),
        ]
    )
    part = s3d.extrude(name, outline, t, both=True)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(t), t, both=True), x=inner_right + t / 2, y=pin_y, ry=90)
    s3d.join(part, pin)
    pin_bore(part, bore_d, inner_right, pin_y)
    underside_relief(part, outline, rim, relief)
    top_panels(part, t, rim, relief, bridge_y, inner_right, inner_left)
    return part


def pin_bore(part, diameter, x, y):
    s3d.hole(part, diameter, on=s3d.Frame((x, y, 0), normal=(1, 0, 0)))


def underside_relief(part, outline, rim, depth):
    s3d.pocket(part, s3d.offset(outline, -rim), depth=depth, on=part.face("bottom"))


def top_panels(part, pitch_unit, rim, depth, bridge_y, right, left):
    top = part.face("top")
    s3d.pocket(
        part,
        s3d.rect(pitch_unit, pitch_unit * 2 - rim),
        depth=depth,
        on=s3d.grid(
            2, 1, pitch_unit * 2, on=top.move(x=-pitch_unit / 2, y=bridge_y + rim + (pitch_unit * 2 - rim) / 2)
        ),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit, pitch_unit + rim),
        depth=depth,
        on=top.move(x=-pitch_unit * 3.5, y=bridge_y + rim + (pitch_unit + rim) / 2),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit, pitch_unit * 1.5),
        depth=depth,
        on=top.move(x=pitch_unit * 2.5, y=bridge_y + rim + pitch_unit * 0.75),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit - rim, pitch_unit - rim * 2),
        depth=depth,
        on=s3d.grid(1, 2, 0, pitch_unit + rim, on=top.move(x=right + pitch_unit / 2, y=-rim)),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit - rim, pitch_unit),
        depth=depth,
        on=top.move(x=right + pitch_unit / 2, y=-pitch_unit * 2.5),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit, pitch_unit - rim * 2),
        depth=depth,
        on=top.move(x=left - pitch_unit, y=pitch_unit / 2),
    )
    s3d.pocket(
        part,
        s3d.rect(pitch_unit / 2, pitch_unit - rim * 2),
        depth=depth,
        on=top.move(x=left - pitch_unit / 2 - rim, y=-pitch_unit),
    )


def swivel_pad(name, flange_d=10, flange_h=1, stem_d=4, stem_h=4, bore_d=3, bore_h=2):
    stem = s3d.at(s3d.cylinder(name, stem_d, stem_h), z=-stem_h / 2 - flange_h / 2)
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=stem_h / 2 - flange_h / 2)
    pad = s3d.join(stem, flange)
    s3d.hole(pad, bore_d, depth=bore_h, on=s3d.Frame((0, 0, -stem_h / 2 - flange_h / 2), normal=(0, 0, -1)))
    return pad


def moving_jaw_plate(name, width=31, height=21, thickness=1.5, web=0.5, lip=0.5):
    half_height = height / 2
    outer_x = thickness / 2
    inner_x = outer_x - web
    back_x = -outer_x
    section = s3d.poly(
        [
            (back_x, -half_height),
            (outer_x, -half_height),
            (outer_x, half_height),
            (back_x, half_height),
            (back_x, half_height - lip),
            (inner_x, half_height - lip),
            (inner_x, -half_height + lip),
            (back_x, -half_height + lip),
        ]
    )
    plate = s3d.extrude(name, section, width, both=True)
    return s3d.at(plate, rx=90)


def tommy_bar(name, shaft_d=5, shaft_l=77.5, cap_d=10, cap_t=2.5):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    lower = s3d.at(s3d.extrude("lower_cap", s3d.circle(cap_d), cap_t, both=True), z=-40)
    upper = s3d.at(s3d.extrude("upper_cap", s3d.circle(cap_d), cap_t, both=True), z=40)
    return s3d.join(shaft, lower, upper)
