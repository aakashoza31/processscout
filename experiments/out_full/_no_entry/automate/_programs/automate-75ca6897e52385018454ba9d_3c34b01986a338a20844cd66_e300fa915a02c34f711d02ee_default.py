import math
import sand3d as s3d


def linear_axis_drive():
    fixed_support = fixed_support_body()
    moving_carriage = carriage(fixed_support, "moving_carriage", x=4.24, y=-156.49, z=51.66, rx=-90)
    return s3d.assembly("linear_axis_drive", fixed_support, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-31.3, 31.3))
    return moving_carriage


def fixed_support_body():
    mounting_screw_1 = s3d.transform(mounting_screw("mounting_screw_1"), x=13.74, y=-60.04, z=22.21, rx=180)
    motor_mount_bracket_1 = s3d.transform(
        motor_mount_bracket("motor_mount_bracket"), x=-1.76, y=-66.29, z=41.86, rx=180, rz=-90
    )
    mounting_screw_2 = s3d.transform(mounting_screw("mounting_screw_2"), x=-17.26, y=-60.04, z=22.21, rx=180)
    limit_switch_bracket_1 = s3d.transform(
        limit_switch_bracket("limit_switch_bracket"), x=-25.76, y=-117.3, z=66.76, ry=90, rz=180
    )
    m3_mounting_screw_1 = s3d.transform(m3_mounting_screw("m3_mounting_screw_1"), x=13.63, y=-106.52, z=34.01, rx=180)
    m3_short_screw_1 = s3d.transform(m3_short_screw("m3_short_screw"), x=-32.01, y=-122.08, z=49.36, rx=-90, rz=90)
    stepped_belt_pulley_1 = s3d.transform(
        stepped_belt_pulley("stepped_belt_pulley"), x=-1.76, y=-90.64, z=38.26, rx=180
    )
    m3_mounting_screw_2 = s3d.transform(m3_mounting_screw("m3_mounting_screw_2"), x=-17.37, y=-106.52, z=34.01, rx=180)
    rod_support_bracket_1 = s3d.transform(
        rod_support_bracket("rod_support_bracket"), x=-1.76, y=-113.64, z=49.26, rx=-90, rz=180
    )
    m3_long_screw_1 = s3d.transform(m3_long_screw("m3_long_screw_1"), x=13.71, y=-75.62, z=14.71, rx=180)
    stepper_motor_1 = s3d.transform(stepper_motor("stepper_motor"), x=-1.76, y=-90.64, z=62.26, rx=180)
    m3_long_screw_2 = s3d.transform(m3_long_screw("m3_long_screw_2"), x=-17.29, y=-75.62, z=14.71, rx=180)
    return s3d.group(
        "fixed_support",
        mounting_screw_1,
        motor_mount_bracket_1,
        mounting_screw_2,
        limit_switch_bracket_1,
        m3_mounting_screw_1,
        m3_short_screw_1,
        stepped_belt_pulley_1,
        m3_mounting_screw_2,
        rod_support_bracket_1,
        m3_long_screw_1,
        stepper_motor_1,
        m3_long_screw_2,
    )


def moving_carriage_body(name):
    bearing_axle_1 = s3d.transform(bearing_axle(f"{name}_bearing_axle"), x=-27.63, y=-13.45, z=290.63, rx=-90, rz=180)
    idler608_1 = s3d.transform(tube(f"{name}_idler608_1", d=22, length=7, bore=8), x=-27.5, y=-29.2, z=291.5, rx=90)
    flanged_bearing_spacer_1 = s3d.transform(
        flanged_bearing_spacer(f"{name}_flanged_bearing_spacer_1"), x=-27.5, y=-17.2, z=291.5, rx=-90
    )
    flanged_bearing_spacer_2 = s3d.transform(
        flanged_bearing_spacer(f"{name}_flanged_bearing_spacer_2"), x=-27.5, y=-29.2, z=291.5, rx=90
    )
    guide_rod_1 = s3d.transform(guide_rod(f"{name}_guide_rod"), z=139.5)
    idler608_2 = s3d.transform(tube(f"{name}_idler608_2", d=22, length=7, bore=8), x=-27.5, y=-17.2, z=291.5, rx=90)
    linear_bearing_carriage_1 = s3d.transform(
        linear_bearing_carriage(f"{name}_linear_bearing_carriage"), x=-3.04, y=-7.05, z=295.46, rx=-90, rz=180
    )
    belt_idler_1 = s3d.transform(tube(f"{name}_belt_idler", d=12, length=5, bore=8.5), x=-27.5, y=-23.2, z=291.5, rx=90)
    return s3d.group(
        name,
        bearing_axle_1,
        idler608_1,
        flanged_bearing_spacer_1,
        flanged_bearing_spacer_2,
        guide_rod_1,
        idler608_2,
        linear_bearing_carriage_1,
        belt_idler_1,
    )


def bearing_axle(
    name, shaft_d=8, shaft_l=50, collar_d=12, collar_l=8, marking_size=7, marking_h=0.5, axis_x=-0.13, axis_y=-0.87
):
    bottom = -(shaft_l + collar_l + marking_h) / 2
    axle = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=axis_x, y=axis_y, z=bottom + shaft_l / 2
    )
    collar = s3d.at(
        s3d.extrude(name + "_collar", s3d.circle(collar_d), collar_l, both=True),
        x=axis_x,
        y=axis_y,
        z=bottom + shaft_l + collar_l / 2,
    )
    marking = raised_marking(
        name + "_marking", marking_size, marking_h, bottom + shaft_l + collar_l, collar_d / 2 - marking_size / 4
    )
    return s3d.join(axle, collar, marking)


def raised_marking(name, size, height, z, y):
    return s3d.at(s3d.extrude(name, s3d.text("850", size), height), y=y, z=z)


def mounting_screw(name, shaft_d=4, shaft_l=10, head_d=7, head_l=4):
    shaft = s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.transform(shaft, z=-2.25)
    head = s3d.extrude(name + "_head", s3d.circle(head_d), head_l, both=True)
    head = s3d.transform(head, z=4.75)
    tab = s3d.extrude(name + "_tab", s3d.rect(head_d * 0.28, head_d * 0.10), 0.5, both=True)
    tab = s3d.transform(tab, x=head_d * 0.30, y=head_d * 0.20, z=7)
    s3d.join(shaft, head, tab)
    s3d.hole(shaft, 1, on=s3d.bbox(shaft, "+Z").move(x=-head_d * 0.25), depth=0.5)
    return shaft


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def motor_mount_bracket(
    name,
    width=32.5,
    depth=42,
    height=26.8,
    top_t=7,
    foot_t=5,
    web_t=8.5,
    lip=4,
    small_d=3.4,
    large_d=4.4,
    pitch=31,
    notch_d=22,
    relief=1,
):
    outer = width / 2 - lip
    inner = outer - web_t
    top_z = height / 2 - relief
    plate = s3d.transform(
        s3d.extrude(name, s3d.rect(width - lip, depth), top_t, both=True), x=-lip / 2, z=top_z - top_t / 2
    )
    web = s3d.transform(
        s3d.extrude("web", s3d.rect(web_t, depth), height - relief, both=True), x=(outer + inner) / 2, z=-relief / 2
    )
    foot = s3d.transform(
        s3d.extrude("foot", s3d.rect(web_t + lip, depth), foot_t, both=True),
        x=(inner + width / 2) / 2,
        z=-height / 2 + foot_t / 2,
    )
    plate = s3d.join(plate, web, foot, raised_mark(width, top_z, relief))
    plate = bracket_bores(plate, small_d, large_d, pitch, top_z)
    return s3d.hole(plate, notch_d, on=s3d.Frame((24.35, 0, -height / 2 + foot_t)), depth=foot_t)


def bracket_bores(ob, small_d, large_d, pitch, top_z):
    ob = s3d.hole(ob, small_d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((8.85, 0, top_z))))
    return s3d.hole(ob, large_d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((-6.25, 0, top_z))))


def raised_mark(width, z, t):
    left = -width / 2
    outline = s3d.poly(
        [
            (left, 9.51),
            (12, 9.51),
            (12, 0),
            s3d.spline([(12, 0), (11, -5), (8, -9), (3, -10), (-1, -9), (-4, -5)]),
            (left, -13),
            (left, -6.5),
            (-5.5, 0.3),
            (-5.5, 3.5),
            (left, 3.5),
        ]
    )
    mark = s3d.at(s3d.extrude("raised_mark", outline, t), z=z)
    opening = s3d.poly(
        [
            (-0.5, 3.5),
            (7.3, 3.5),
            s3d.spline([(7.3, 3.5), (7, -1), (5.5, -3.5), (3, -4), (0.5, -3), (-0.5, 0)]),
            (-0.5, 3.5),
        ]
    )
    return s3d.pocket(mark, opening, depth=t, on=s3d.Frame((0, 0, z + t)))


def limit_switch_bracket(name, length=40, width=15, thickness=1, pad_width=14.95, pad_depth=10.02, hole_diameter=3.5):
    flange = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    flange = s3d.at(flange, z=-2.5)
    pad = s3d.extrude("raised_switch_pad", s3d.rect(pad_width, pad_depth), 5, both=True)
    pad = s3d.at(pad, x=6.955, y=-0.15, z=0.5)
    s3d.join(flange, pad)
    s3d.hole(flange, hole_diameter, on=[s3d.local(flange, -3, 4.84, 0), s3d.local(flange, 17, 4.84, 0)])
    return flange


def flanged_bearing_spacer(name):
    profile = [(9.1, -5), (15.1, -5), (13.1, -3), (13.1, 3), (15.1, 5), (11.1, 5), (11.1, -3.5), (9.1, -3.5)]
    return s3d.revolve(name, profile)


def m3_mounting_screw(
    name, shaft_d=3, shaft_l=16, head_d=5.5, head_h=4, marking_h=0.5, marking_size=3, marking_y=2, cx=0.11, cy=-0.38
):
    head_z = shaft_l / 2 - marking_h / 2
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=cx, y=cy, z=head_z - head_h / 2 - shaft_l / 2
    )
    head = s3d.at(s3d.extrude(name + "_head", s3d.circle(head_d), head_h, both=True), x=cx, y=cy, z=head_z)
    body = s3d.join(shaft, head)
    marking = m3_mounting_screw_raised_marking(name + "_mark", "3.16", marking_size, marking_h)
    return s3d.join(body, s3d.at(marking, y=marking_y, z=head_z + head_h / 2))


def m3_mounting_screw_raised_marking(name, label, size, height):
    return s3d.extrude(name, s3d.text(label, size), height)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 279.0, both=True))


def m3_short_screw(
    name,
    shaft_d=3,
    shaft_l=10,
    head_d=5.5,
    head_h=4,
    label_h=0.5,
    label_size=3.8,
    label_y=1.95,
    axis_x=-0.06,
    axis_y=-0.39,
):
    height = shaft_l + head_h + label_h
    shaft_z = (shaft_l - height) / 2
    head_z = shaft_z + (shaft_l + head_h) / 2
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=axis_x, y=axis_y, z=shaft_z)
    head = s3d.at(s3d.extrude(name + "_head", s3d.circle(head_d), head_h, both=True), x=axis_x, y=axis_y, z=head_z)
    marking = raised_label(name + "_label", "3-10", label_size, label_h)
    marking = s3d.at(marking, y=label_y, z=height / 2 - label_h)
    return s3d.join(shaft, head, marking)


def raised_label(name, label, size, height):
    return s3d.extrude(name, s3d.text(label, size), height)


def stepped_belt_pulley(name, flange_d=18, bore_d=5, hub_d=12.4, lower_h=5, hub_h=7):
    lower = s3d.at(s3d.extrude(name + "_lower", s3d.circle(flange_d), lower_h, both=True), z=-4.5)
    upper = s3d.at(s3d.extrude(name + "_upper", s3d.circle(flange_d), 2, both=True), z=6)
    hub = s3d.at(s3d.extrude(name + "_hub", s3d.circle(hub_d), hub_h, both=True), z=1.5)
    pulley = s3d.join(lower, upper, hub)
    s3d.hole(pulley, bore_d)
    return pulley


def rod_support_bracket(
    name,
    length=42,
    depth=12,
    height=22,
    rail=7,
    upright_width=10,
    edge=1,
    roof_radius=2,
    bore=3.35,
    pitch=31,
    seat_d=8.2,
    seat_x=-6,
    seat_y=-2.4,
    tongue_width=4.4,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(length, depth - edge), rail, both=True), y=-edge / 2, z=-height / 2 + rail / 2
    )
    upright = rounded_upright("upright", upright_width, depth - edge, height - rail, roof_radius)
    upright = s3d.transform(upright, x=length / 2 - upright_width / 2, y=-edge / 2, z=-height / 2 + rail)
    bracket = s3d.join(base, upright)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_width, edge), rail, both=True),
        x=tongue_width / 2,
        y=depth / 2 - edge / 2,
        z=-height / 2 + rail / 2,
    )
    bracket = s3d.join(bracket, tongue)
    s3d.hole(
        bracket,
        bore,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, -depth / 2, -height / 2 + rail / 2), normal=(0, -1, 0))),
    )
    s3d.hole(bracket, 3, on=s3d.Frame((length / 2, -edge / 2, height / 2 - roof_radius - 0.5), normal=(1, 0, 0)))
    rod_seat(bracket, seat_d, seat_x, seat_y, depth / 2, -height / 2 + rail, rail)
    return bracket


def rounded_upright(name, width, depth, height, radius):
    p = s3d.poly(
        [
            (-depth / 2, 0),
            (depth / 2, 0),
            (depth / 2, height - radius),
            s3d.arc(center=(depth / 2 - radius, height - radius), r=radius, start=0, end=90),
            (-depth / 2 + radius, height),
            s3d.arc(center=(-depth / 2 + radius, height - radius), r=radius, start=90, end=180),
        ]
    )
    ob = s3d.extrude(name, p, width, both=True)
    return s3d.transform(ob, rx=90, rz=90)


def rod_seat(ob, diameter, x, y, half_depth, top, thickness):
    r = diameter / 2
    angle = 20
    dx = r * math.cos(math.radians(angle))
    dy = -r * math.sin(math.radians(angle))
    spread = (half_depth + y + dy) * 0.59 / 0.81
    profile = s3d.poly(
        [
            (x + dx + spread, -half_depth),
            (x + dx, y + dy),
            s3d.arc(center=(x, y), r=r, start=-angle, end=180 + angle),
            (x - dx - spread, -half_depth),
        ]
    )
    tool = s3d.at(s3d.extrude("seat", profile, thickness), z=top - thickness)
    return s3d.cut(ob, tool)


def m3_long_screw(
    name, shaft_d=3, shaft_l=25, head_d=5.5, head_l=4, mark_h=0.5, mark_size=3.5, mark_y=1.9, axis_x=0.03, axis_y=-0.48
):
    height = shaft_l + head_l + mark_h
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=axis_x, y=axis_y, z=(shaft_l - height) / 2
    )
    head = s3d.at(
        s3d.extrude("head", s3d.circle(head_d), head_l, both=True),
        x=axis_x,
        y=axis_y,
        z=height / 2 - mark_h - head_l / 2,
    )
    marking = m3_long_screw_raised_label("3-25", mark_size, mark_h, height / 2 - mark_h, mark_y)
    return s3d.join(shaft, head, marking)


def m3_long_screw_raised_label(label, size, height, z, y):
    return s3d.at(s3d.extrude("size_label", s3d.text(label, size), height), y=y, z=z)


def stepper_motor(
    name,
    width=42,
    height=62,
    bore_d=3,
    boss_d=22,
    shaft_d=5,
    corner=5,
    boss_h=2,
    shaft_h=22,
    bore_depth=25,
    bore_radius=21.92,
):
    body_h = height - boss_h - shaft_h
    top = height / 2 - shaft_h - boss_h
    motor = s3d.at(s3d.extrude(name, s3d.rect(width, width, chamfer=corner), body_h, both=True), z=top - body_h / 2)
    mounting_bores(motor, bore_d, bore_depth, bore_radius, top)
    boss = s3d.at(s3d.extrude("shaft_boss", s3d.circle(boss_d), boss_h, both=True), z=top + boss_h / 2)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=top + boss_h + shaft_h / 2)
    return s3d.join(motor, boss, shaft)


def mounting_bores(part, diameter, depth, radius, top):
    return s3d.hole(part, diameter, depth=depth, on=s3d.ring(4, radius, start=45).move(z=top))


def linear_bearing_carriage(name, width=76.07, depth=35.07, height=26.1, run=25, corner=5, bore=8.3):
    x0 = -width / 2
    y0 = depth / 2 - 1.075 - run
    side_profile = s3d.poly(
        [
            (x0, 8.05),
            (-18.04, 8.05),
            (-18.04, -3.05),
            s3d.arc(center=(-13.04, -3.05), r=corner, start=180, end=270),
            (-8.96, -8.05),
            s3d.arc(center=(-3.04, -7.05), r=6, start=189.59, end=318.19),
            (31.46, -11.05),
            (31.46, 4.05),
            (8.46, 4.05),
            s3d.arc(center=(1.46, 4.05), r=7, start=0, end=56.3),
            (5.34, 12.05),
            (-11.04, 12.05),
            (-11.04, 11.05),
            (-14.04, 11.05),
            s3d.arc(center=(-14.04, 16.05), r=corner, start=270, end=216.87),
            (x0, 13.05),
        ]
    )
    core = s3d.at(s3d.extrude("core", side_profile, run, both=True), rx=90, y=y0 + run / 2)
    plan = s3d.poly(
        [
            (x0 + 9, y0),
            (31.46, y0),
            (31.46, y0 + run),
            (x0 + 9, y0 + run),
            s3d.arc(center=(x0 + 9, y0 + run - 9), r=9, start=90, end=180),
            (x0, y0 + 9),
            s3d.arc(center=(x0 + 9, y0 + 9), r=9, start=180, end=270),
        ]
    )
    core = s3d.intersect(core, s3d.extrude("plan", plan, height, both=True))
    boss = s3d.at(s3d.cone("boss", 18, 2.5, d2=10), x=24.46, y=3.96, z=4.05)
    boss = s3d.intersect(boss, s3d.extrude("limit", s3d.rect(62.92, depth), height, both=True))
    ob = s3d.join(core, boss, carriage_foot("right_foot", 10, 26.46, y0), carriage_foot("left_foot", 6, 3.96, y0))
    ob.name = name
    slit = s3d.at(s3d.extrude("split", s3d.rect(36, run), 1, both=True), x=16, y=y0 + run / 2, z=-6.42)
    ob = s3d.cut(ob, slit)
    s3d.hole(ob, bore, on=s3d.Frame(origin=(-3.04, y0, -7.05), normal=(0, -1, 0)))
    s3d.hole(ob, 4.35, on=s3d.Frame(origin=(14.14, y0, -2.55), normal=(0, -1, 0)))
    s3d.hole(ob, 4.5, on=(-28.04, 3.96))
    s3d.hole(ob, 8.35, on=(24.46, 3.96))
    return ob


def carriage_foot(name, width, x, y):
    inner = s3d.at(s3d.extrude(name, s3d.rect(width, 5), 7, both=True), x=x, y=y - 2.5, z=-2.45)
    outer = s3d.at(s3d.extrude("toe", s3d.rect(width, 4), 4, both=True), x=x, y=y - 7, z=-2.55)
    return s3d.join(inner, outer)
