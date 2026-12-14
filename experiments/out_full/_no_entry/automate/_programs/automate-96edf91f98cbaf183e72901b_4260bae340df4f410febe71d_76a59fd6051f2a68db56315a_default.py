import sand3d as s3d


def formula_race_car():
    main_chassis = main_chassis_body()
    right_front_wheel = wheel_axle(main_chassis, "right_front_wheel", x=-39.82, y=16.58, z=16.46, rx=90)
    rear_wing_carriage = wing_carriage(main_chassis, "rear_wing_carriage", x=-98.83, y=-0.03, z=32.96, ry=-90)
    left_front_wheel = wheel_axle(main_chassis, "left_front_wheel", x=-39.82, y=-32.54, z=16.46, rx=90)
    right_rear_wheel = wheel_axle(main_chassis, "right_rear_wheel", x=44.21, y=16.58, z=16.46, rx=90)
    left_rear_wheel = wheel_axle(main_chassis, "left_rear_wheel", x=44.21, y=-16.64, z=16.46, rx=-90)
    return s3d.assembly(
        "formula_race_car",
        main_chassis,
        right_front_wheel,
        rear_wing_carriage,
        left_front_wheel,
        right_rear_wheel,
        left_rear_wheel,
    )


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel = s3d.at(wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def wing_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rear_wing = s3d.at(rear_wing_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rear_wing, frame, kind="prismatic", range=(-169.6, 0))
    return rear_wing


def main_chassis_body():
    front_wing_piece = s3d.transform(front_wing("main_chassis_front_wing"), x=81.05, y=-0.03, z=12.09, rx=180)
    nose_fairing_piece = s3d.transform(nose_fairing("main_chassis_nose_fairing"), x=10.17, y=-0.03, z=14.16, rz=90)
    car_chassis_piece = s3d.transform(car_chassis("main_chassis_car_chassis"), x=-14.83, y=-0.03, z=26.28, rx=180)
    return s3d.group("main_chassis", front_wing_piece, nose_fairing_piece, car_chassis_piece)


def wheel_body(name):
    wheel_piece = s3d.transform(wheel(f"{name}_piece"), z=-7.95, rx=90)
    return s3d.group(name, wheel_piece)


def rear_wing_carriage_body(name):
    rear_wing_piece = s3d.transform(rear_wing(f"{name}_piece"), x=7.87, z=-14.09, ry=90, rz=180)
    return s3d.group(name, rear_wing_piece)


def front_wing(
    name,
    w=35.75,
    length=65,
    h=19.26,
    top=8.13,
    root_radius=67.6,
    root_x=-27.88,
    root_z=55.72,
    tip_radius=41.71,
    tip_x=-12.36,
    tip_z=39.79,
    panel_left=-10.42,
    panel_right=11.88,
    root_span=27.71,
    slot_width=6,
    groove_depth=6,
    groove_height=7,
    shoulder_y=16.34,
    shoulder_x=-13.42,
    shoulder_r=3,
    nose_y=5,
    blend=3.85,
    plan_radius=136.175,
    plan_x=-32.19,
    plan_y=121.56,
):
    root = foil(name, -w / 2, w / 2, length, top, root_radius, root_x, root_z)
    boundary = s3d.at(s3d.extrude("root_boundary", s3d.circle(plan_radius * 2), h * 4, both=True), x=plan_x, y=-plan_y)
    boundary = s3d.intersect(boundary, s3d.transform(s3d.copy(boundary), mirror="y"))
    root = s3d.intersect(root, boundary)
    panel = foil("panel", panel_left, panel_right, length, top, tip_radius, tip_x, tip_z)
    wing = s3d.join(root, panel)
    outline = s3d.poly(
        [
            (-w / 2, 0),
            (w / 2, 0),
            (w / 2, nose_y),
            (panel_right, nose_y * 2),
            (panel_right, length / 2),
            (panel_left, length / 2),
            (panel_left, shoulder_y),
            s3d.arc(center=(shoulder_x, shoulder_y), r=shoulder_r, start=0, end=-90),
            (-w / 2, root_span / 2),
        ]
    )
    half = s3d.at(s3d.extrude("plan", outline, h * 2, both=True), z=top - h / 2)
    wing = s3d.intersect(wing, s3d.join(half, s3d.transform(s3d.copy(half), mirror="y")))
    s3d.pocket(wing, s3d.rect(w * 2, slot_width), depth=groove_depth, on=s3d.Frame((0, 0, top)))
    tool = s3d.at(
        s3d.extrude("rear_groove", s3d.rect(groove_depth, root_span - 2 * blend), groove_height, both=True),
        x=-w / 2 + groove_depth / 2,
        z=-groove_height / 2,
    )
    return s3d.cut(wing, tool)


def foil(name, left, right, span, top, radius, cx, cz):
    import math

    bottom_left = cz - math.sqrt(radius**2 - (left - cx) ** 2)
    bottom_right = cz - math.sqrt(radius**2 - (right - cx) ** 2)
    a = math.degrees(math.atan2(bottom_left - cz, left - cx))
    b = math.degrees(math.atan2(bottom_right - cz, right - cx))
    profile = s3d.poly(
        [(left, top), (left, bottom_left), s3d.arc(center=(cx, cz), r=radius, start=a, end=b), (right, top)]
    )
    return s3d.at(s3d.extrude(name, profile, span, both=True), rx=90)


def nose_fairing(name, w=40, length=60, thickness=8):
    narrow = w * 0.2
    profile = s3d.poly(
        [(-narrow / 2, -length / 2), (narrow / 2, -length / 2), (w / 2, length / 2), (-w / 2, length / 2)]
    )
    return s3d.extrude(name, profile, thickness, both=True)


def car_chassis(name, length=168, width=65, height=42.5, deck=20, rail=29.22, groove=6, bore=19):
    top = 22.32
    bottom = top - deck
    ob = s3d.at(s3d.extrude(name, chassis_plan(length, width, rail), deck), z=bottom)
    side = s3d.poly(
        [
            (-length / 2, bottom),
            s3d.arc(center=(-64, bottom), r=deck, start=180, end=90),
            (length / 2, top),
            (length / 2, -height),
            (-length / 2, -height),
        ]
    )
    s3d.intersect(ob, s3d.at(s3d.extrude("nose crown", side, width, both=True), rx=90))
    s3d.join(ob, underbody(length, top - height, bottom))
    s3d.hole(ob, bore, on=s3d.Frame((-length / 2, 0, -6.68), normal=(-1, 0, 0)), depth=52)
    s3d.pocket(ob, s3d.rect(length * 2, groove), depth=groove, on=s3d.Frame((0, 0, top)))
    axle_holes(ob, groove, top - 12.5, 84.03, -24.99)
    return ob


def chassis_plan(length, width, rail):
    h = rail / 2
    return s3d.poly(
        [
            (-length / 2, -h),
            s3d.arc(center=(-43.49, 22.31), r=54.81, start=222, end=270),
            (-43.49, -17.61),
            s3d.tangent_arc((-40.49, -h)),
            (-9.49, -h),
            s3d.tangent_arc((-6.49, -17.61)),
            (-6.49, -width / 2),
            (17.94, -width / 2),
            s3d.tangent_arc((24.77, -25.67)),
            (27.52, -17.61),
            s3d.tangent_arc((30.52, -h)),
            (78, -h),
            (length / 2, -10),
            (length / 2, 10),
            (78, h),
            (30.52, h),
            s3d.tangent_arc((27.52, 17.61)),
            (24.77, 25.67),
            s3d.tangent_arc((17.94, width / 2)),
            (-6.49, width / 2),
            (-6.49, 17.61),
            s3d.tangent_arc((-9.49, h)),
            (-40.49, h),
            s3d.tangent_arc((-43.49, 17.61)),
            (-43.49, width / 2),
            s3d.arc(center=(-43.49, -22.31), r=54.81, start=90, end=138),
        ]
    )


def underbody(length, low, high):
    upper = high + 12
    shape = s3d.body(
        "keel",
        [(-length / 2, 23.07), (-56, 23.07), (-50, 27), (-28, 27), (0, 27), (25, 20), (42, 1)],
        upper,
        [(-length / 2, low + 2), (-56, low + 2), (-55, low), (-28, low), (0, -15), (25, -4), (42, high)],
        n=2,
    )
    return s3d.at(shape, rz=-90)


def axle_holes(ob, d, z, pitch, start):
    frame = s3d.Frame((start + pitch / 2, -32.5, z), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=frame))


def wheel(name):
    ob = s3d.extrude(name, s3d.circle(33.0), 15.89, both=True)
    s3d.hole(ob, 6.0)
    return s3d.at(ob, rx=90)


def rear_wing(
    name, w=28, length=65, outer_d=27, groove_d=23.07, wing_t=5, wing_span=15.67, zc=7.87, wing_z=1.03, wing_x=-0.615
):
    profile = s3d.poly(
        [
            (-outer_d / 2, 0),
            s3d.arc(center=(0, 0), r=outer_d / 2, start=180, end=360),
            (groove_d / 2, 0),
            s3d.arc(center=(0, 0), r=groove_d / 2, start=360, end=180),
        ]
    )
    saddle = s3d.extrude(name, profile, w, on=s3d.Frame((-w / 2, 0, zc), normal=(1, 0, 0), up=(0, 0, 1)))
    wing = s3d.extrude("wing", s3d.slot(wing_span + wing_t, wing_t), length, both=True)
    wing = s3d.at(wing, rx=90, x=wing_x, z=wing_z)
    saddle = s3d.join(saddle, wing)
    saddle = saddle_groove(saddle, groove_d, w, zc)
    return saddle


def saddle_groove(ob, diameter, width, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((width / 2, 0, height), normal=(1, 0, 0)))
