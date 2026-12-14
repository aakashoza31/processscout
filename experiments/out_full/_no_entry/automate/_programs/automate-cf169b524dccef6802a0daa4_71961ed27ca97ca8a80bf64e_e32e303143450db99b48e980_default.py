import math
import sand3d as s3d


def ball_handle_clamp():
    knob = knob_body()
    female_clamp_carrier = clamp(knob, "female_clamp_carrier", x=-0.02, y=-9.68, z=50.21, rx=158.06)
    male_clamp_arm = clamp_arm(female_clamp_carrier, "male_clamp_arm", y=-21.34, z=24.5, ry=90)
    return s3d.assembly("ball_handle_clamp", knob, female_clamp_carrier, male_clamp_arm)


def clamp(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier = s3d.at(female_clamp_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", carrier, frame, kind="continuous")
    return carrier


def clamp_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm = s3d.at(male_clamp_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", arm, frame, kind="continuous")
    return arm


def knob_body():
    core = s3d.transform(knob_core("knob_core"), x=-0.02, y=-6.94, z=57.01, rx=-21.94)
    lower = s3d.transform(knob_lower_shell("knob_lower_shell"), x=-0.02, y=5.91, z=88.94, rx=-21.94)
    upper = s3d.transform(knob_upper_shell("knob_upper_shell"), x=-0.02, y=18.06, z=119.08, rx=21.94, rz=180)
    spindle = s3d.transform(internal_spindle("internal_spindle"), x=-0.02, y=-2.58, z=67.83, rx=-21.94)
    bearing_piece = s3d.transform(bearing("bearing"), x=-0.02, y=-9.68, z=50.21, rx=-21.94)
    return s3d.group("knob", core, lower, upper, spindle, bearing_piece)


def female_clamp_carrier_body(name):
    female = s3d.transform(female_clamp(f"{name}_female_clamp"), x=0.4, y=1.65, z=15.2, ry=90, rz=180)
    retainer = s3d.transform(bearing_retainer(f"{name}_bearing_retainer"), z=0.5, rx=180)
    return s3d.group(name, female, retainer)


def male_clamp_arm_body(name):
    piece = s3d.transform(male_clamp(f"{name}_piece"), x=-8.7, y=24.45, z=0.05, rx=180)
    return s3d.group(name, piece)


def knob_core(
    name,
    diameter=17.5,
    height=19.66,
    foot_d=15,
    foot_h=5,
    bore_d=13.5,
    bore_foot=11.5,
    bore_h=8,
    chord=1.5,
    lip_y=6,
    lip_z=7.17,
    scoop_d=10,
    scoop_y=7.89,
    scoop_z=2.1,
):
    bottom = -height / 2
    shoulder = bottom + foot_h
    rim = shoulder + bore_h
    ob = s3d.at(s3d.cylinder(name, foot_d, foot_h), z=bottom)
    upper = s3d.at(s3d.cylinder("body", diameter, height - foot_h), z=shoulder)
    ob = s3d.join(ob, upper)
    ob = d_socket(ob, bore_foot, chord, bottom, foot_h)
    ob = d_socket(ob, bore_d, chord, shoulder, bore_h)
    reach = diameter
    roof_start = diameter / 2 - (height / 2 - lip_z) / math.tan(math.radians(30))
    removal = yz_prism(
        "open_front",
        [
            (-reach, rim),
            (lip_y, rim),
            (lip_y, lip_z),
            (roof_start, lip_z),
            (diameter / 2, height / 2),
            (-reach, height / 2),
        ],
        diameter * 2,
    )
    ob = s3d.cut(ob, removal)
    ob = transverse_scoop(ob, diameter, scoop_d, scoop_y, scoop_z, lip_y, rim)
    return ob


def yz_prism(name, points, length):
    return s3d.at(s3d.extrude(name, s3d.poly(points), length, both=True), rx=90, rz=90)


def d_socket(ob, diameter, chord, z, depth):
    radius = diameter / 2
    angle = math.degrees(math.asin(chord / radius))
    x = math.sqrt(radius * radius - chord * chord)
    profile = s3d.poly([(x, chord), s3d.arc(center=(0, 0), r=radius, start=180 - angle, end=360 + angle), (x, chord)])
    return s3d.pocket(ob, profile, depth=depth, on=s3d.Frame((0, 0, z + depth)))


def transverse_scoop(ob, width, diameter, y, z, wall, rim):
    tool = s3d.at(s3d.cylinder("scoop", diameter, width * 2), y=y, z=z, ry=90, x=-width)
    span = width
    slope = math.tan(math.radians(10))
    limit = yz_prism(
        "scoop_limit",
        [(-span, -span), (wall + (rim + span) * slope, -span), (wall + (rim - span) * slope, span), (-span, span)],
        width * 2,
    )
    tool = s3d.intersect(tool, limit)
    return s3d.cut(ob, tool)


def knob_lower_shell(name, diameter=65, bore_d=17.5, roof_depth=17.5):
    radius = diameter / 2
    cap = s3d.at(s3d.sphere(name, diameter), z=-radius / 2)
    trim = s3d.at(s3d.box("trim", diameter * 2, diameter * 2, radius), z=-radius / 2)
    cap = s3d.intersect(cap, trim)
    return underside_bore(cap, bore_d, radius, roof_depth)


def underside_bore(ob, diameter, radius, roof_depth):
    entry = s3d.Frame(origin=(0, 0, -radius / 2), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, on=entry, depth=radius - roof_depth)


def female_clamp(
    name, width=29.59, depth=56.99, height=36.8, outer_d=40, bore_d=32, strap_h=30, lug_d=11, pin_d=6, screw_d=4
):
    cx, cy = -9.29, 1.49
    cz = (height - strap_h) / 2 - 3
    part = s3d.at(
        s3d.extrude(
            name,
            s3d.poly(
                [
                    (0, -outer_d / 2),
                    s3d.arc((0, 0), outer_d / 2, -90, 90),
                    (0, bore_d / 2),
                    s3d.arc((0, 0), bore_d / 2, 90, -90),
                ]
            ),
            strap_h,
            both=True,
        ),
        x=cx,
        y=cy,
        z=cz,
    )
    leg_width = (outer_d - bore_d) / 2
    leg_bottom = -depth / 2
    leg_top = cy - bore_d / 2
    leg = clamp_leg(leg_width, leg_top - leg_bottom, strap_h, -23.26 - (leg_top + leg_bottom) / 2, screw_d)
    leg = s3d.at(leg, rx=90, rz=90, x=cx + leg_width / 2, y=(leg_top + leg_bottom) / 2, z=cz)
    lug_y = depth / 2 - lug_d / 2
    lug = s3d.extrude("hinge", s3d.circle(lug_d), strap_h, both=True)
    s3d.hole(lug, pin_d, on=lug.face("top"))
    lug = s3d.at(lug, x=cx, y=lug_y, z=cz)
    boss_length = pin_d
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(strap_h), boss_length, both=True),
        ry=90,
        x=width / 2 - 3.09 - boss_length / 2,
        y=1.65,
        z=cz,
    )
    part = s3d.join(part, leg, lug, boss)
    part = hinge_gap(part, cx, lug_y, cz, lug_d, strap_h / 3, 0.31)
    part = grip_ribs(part, cx, cy, cz, bore_d / 2, strap_h)
    return part


def clamp_leg(thickness, length, height, hole_offset, hole_d):
    leg = s3d.extrude("leg", s3d.rect(length, height), thickness, both=True)
    return s3d.hole(leg, hole_d, on=leg.face("top").move(x=hole_offset))


def hinge_gap(part, cx, cy, cz, diameter, gap, land):
    tool = s3d.at(
        s3d.extrude("hinge_gap", s3d.rect(diameter * 2, diameter * 2), gap, both=True),
        x=cx + land - diameter,
        y=cy,
        z=cz,
    )
    return s3d.cut(part, tool)


def grip_ribs(part, cx, cy, cz, radius, height):
    frames = s3d.ring(4, radius, start=-75, angle=100, on=s3d.Frame((cx, cy, cz)))
    rib = s3d.extrude("grip", s3d.rect(1, 1), height, both=True)
    return s3d.join(part, s3d.at(rib, on=frames))


def knob_upper_shell(name, diameter=65):
    center_z = -diameter / 4
    ball = s3d.at(s3d.sphere(name, diameter), z=center_z - diameter / 2)
    lower = s3d.extrude("lower_tool", s3d.rect(2 * diameter, 2 * diameter), diameter, both=True)
    lower = s3d.at(lower, z=center_z - diameter / 2)
    return s3d.cut(ball, lower)


def internal_spindle(
    name,
    body_d=17.5,
    body_l=30,
    mid_d=13.5,
    mid_l=8,
    tip_d=11.5,
    tip_l=5,
    lower_flat=1.5,
    shoulder_flat=6,
    notch_flat=4,
    shoulder_h=4,
    notch_h=3,
):
    total = body_l + mid_l + tip_l
    bottom = -total / 2
    shoulder = bottom + tip_l + mid_l
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l), z=shoulder)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(mid_d), mid_l), z=bottom + tip_l)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l), z=bottom)
    lower = s3d.join(middle, tip)
    flat_relief(lower, body_d, lower_flat, bottom, mid_l + tip_l)
    flat_relief(body, body_d, shoulder_flat, shoulder, shoulder_h)
    width = 2 * math.sqrt((body_d / 2) ** 2 - shoulder_flat**2)
    notch = s3d.at(s3d.box("notch", width, body_d, notch_h), y=notch_flat + body_d / 2, z=shoulder + shoulder_h)
    s3d.cut(body, notch)
    return s3d.join(body, lower)


def flat_relief(ob, diameter, flat, z, height):
    tool = s3d.at(s3d.box("flat relief", diameter * 2, diameter, height), y=flat + diameter / 2, z=z)
    return s3d.cut(ob, tool)


def male_clamp(
    name,
    w=22.6,
    d=54.09,
    h=30.1,
    inner_d=32,
    outer_d=40,
    hole_d=4,
    pin_d=5.2,
    cx=8.7,
    cy=2.94,
    ear_x=6.39,
    screw_y=-21.81,
    pin_y=24.45,
    end_angle=110,
    tongue_h=9.2,
    step=0.1,
):
    r = outer_d / 2
    ri = inner_d / 2
    wall = (outer_d - inner_d) / 2
    left = ear_x - wall / 2
    right = ear_x + wall / 2
    outer_end = 360 - math.degrees(math.acos((left - cx) / r))
    inner_end = 360 - math.degrees(math.acos((right - cx) / ri))
    outer_top = (cx + r * math.cos(math.radians(end_angle)), cy + r * math.sin(math.radians(end_angle)))
    inner_top = (cx + ri * math.cos(math.radians(end_angle)), cy + ri * math.sin(math.radians(end_angle)))
    outline = s3d.poly(
        [
            outer_top,
            s3d.arc(center=(cx, cy), r=r, start=end_angle, end=outer_end),
            (left, -d / 2),
            (right, -d / 2),
            (right, cy - ri),
            s3d.arc(center=(cx, cy), r=ri, start=inner_end, end=end_angle),
            outer_top,
        ]
    )
    band = s3d.at(s3d.extrude(name, outline, h - step, both=True), z=-step / 2)
    bridge = s3d.at(
        s3d.extrude(
            "tongue",
            s3d.poly([outer_top, inner_top, (cx, pin_y - pin_d / 2), (cx, pin_y), (cx - pin_d / 2, pin_y)]),
            tongue_h,
            both=True,
        ),
        z=step / 2,
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), h - step, both=True), x=cx, y=pin_y, z=step / 2)
    s3d.join(band, bridge, pin)
    screw_bore(band, hole_d, right, screw_y, wall, -step / 2)
    grip_teeth(band, ri, cx, cy, h - step, step / 2)
    return band


def screw_bore(ob, diameter, x, y, depth, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, y, z), normal=(1, 0, 0)), depth=depth)


def grip_teeth(ob, r, cx, cy, height, z):
    tooth = s3d.extrude("tooth", s3d.rect(1, 1.16), height, both=True)
    frames = s3d.ring(3, r - 0.25, start=120, angle=60, on=s3d.Frame((cx, cy, z)))
    return s3d.join(ob, s3d.at(tooth, on=frames))


def bearing(name):
    ob = s3d.extrude(name, s3d.circle(24.0), 5.0, both=True)
    s3d.hole(ob, 15.0)
    return s3d.at(ob)


def bearing_retainer(name, outer_d=30, height=6, bore_d=22, counterbore_d=24, step_h=1):
    part = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    s3d.hole(part, bore_d)
    s3d.hole(part, counterbore_d, on=s3d.Frame((0, 0, height / 2)), depth=height - step_h)
    return part
