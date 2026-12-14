import math
import sand3d as s3d


def dual_rail_linear_stage():
    linear_rail_1 = linear_rail_1_body()
    carriage = roller_carriage(linear_rail_1, "carriage", y=0.02, z=25.93, ry=-90, rz=180)
    return s3d.assembly("dual_rail_linear_stage", linear_rail_1, carriage)


def roller_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    carriage = s3d.at(carriage_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-192.5, 192.5))
    s3d.joint(f"{name}_spin", carriage, frame_2, kind="continuous")
    return carriage


def linear_rail_1_body():
    upper = s3d.transform(upper_guide_rail("upper_guide_rail_piece"), y=50.02, z=14.02)
    left = s3d.transform(end_support_bracket("end_support_bracket_1"), x=-227.5, y=0.02, z=14.02)
    lower = s3d.transform(lower_guide_rail("lower_guide_rail_piece"), y=-49.98, z=14.02)
    right = s3d.transform(end_support_bracket("end_support_bracket_2"), x=227.5, y=0.02, z=14.02)
    return s3d.group("linear_rail_1_body", upper, left, lower, right)


def carriage_body(name):
    p1 = s3d.transform(wheel_spacer(f"{name}_wheel_spacer_1"), x=-35.19, y=-29.98, z=3.18)
    w1 = s3d.transform(guide_wheel(f"{name}_guide_wheel_1"), x=-35.19, y=30.22, z=11.91)
    p2 = s3d.transform(wheel_spacer(f"{name}_wheel_spacer_2"), x=-35.19, y=30.22, z=3.18)
    p3 = s3d.transform(wheel_spacer(f"{name}_wheel_spacer_3"), x=35.2, y=-29.98, z=3.18)
    w2 = s3d.transform(guide_wheel(f"{name}_guide_wheel_2"), x=-35.19, y=-29.98, z=11.91)
    w3 = s3d.transform(guide_wheel(f"{name}_guide_wheel_3"), x=35.2, y=30.22, z=11.91)
    w4 = s3d.transform(guide_wheel(f"{name}_guide_wheel_4"), x=35.2, y=-29.98, z=11.91)
    pl = s3d.transform(carriage_plate(f"{name}_carriage_plate"), y=0.12, z=-1.59, rx=180)
    p4 = s3d.transform(wheel_spacer(f"{name}_wheel_spacer_4"), x=35.2, y=30.22, z=3.18)
    return s3d.group(name, p1, w1, p2, p3, w2, w3, w4, pl, p4)


def upper_guide_rail(name, length=485, width=20, height=20, bore_d=4.2):
    rail = s3d.transform(s3d.extrude(name, s3d.rect(width, height), length, both=True), ry=90)
    bore = s3d.transform(s3d.extrude("bore_tool", s3d.circle(bore_d), length + 2, both=True), ry=90)
    s3d.cut(rail, bore)
    slot_profile = s3d.poly([(-3.3, 10), (3.3, 10), (2, 8), (2, 6), (3, 5), (3, 4), (-3, 4), (-3, 5), (-2, 6), (-2, 8)])
    slot = s3d.transform(s3d.extrude("slot", slot_profile, length + 2, both=True), ry=90)
    slot_y = s3d.transform(
        s3d.extrude(
            "slot_y",
            s3d.poly([(-3.3, 10), (3.3, 10), (2, 8), (2, 6), (3, 5), (3, 4), (-3, 4), (-3, 5), (-2, 6), (-2, 8)]),
            length + 2,
            both=True,
        ),
        rz=90,
    )
    slot_y = s3d.transform(slot_y, ry=90)
    s3d.cut(rail, slot, s3d.transform(s3d.copy(slot), rz=180), slot_y, s3d.transform(s3d.copy(slot_y), rz=180))
    return rail


def end_support_bracket(
    name,
    width=30,
    length=128,
    height=28,
    window_pitch=100,
    window_size=20.3,
    lip=1.65,
    bore_d=5.3,
    wall=5.5,
    groove_d=4,
    groove_pitch=4.3,
    slot_pitch=8.3,
    slot_z=-7.04,
):
    body = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    end_window(body, width, window_pitch, window_size, lip)
    for side in ("+Z", "-Z"):
        s3d.hole(body, bore_d, depth=wall, on=s3d.grid(1, 2, py=window_pitch, on=s3d.bbox(body, side)))
    for side in ("+Y", "-Y"):
        s3d.hole(body, bore_d, depth=wall, on=s3d.bbox(body, side))
    top_groove(body, width, height, groove_d, groove_pitch)
    lower_slot(body, width, slot_pitch, groove_d, slot_z)
    return body


def end_window(body, width, pitch, size, lip):
    a = size / 2
    b = a - lip
    c = groove = 4.15
    d = c - lip
    profile = s3d.poly(
        [
            (-a, -a),
            (-c, -a),
            (-d, -b),
            (d, -b),
            (c, -a),
            (a, -a),
            (a, -c),
            (b, -d),
            (b, d),
            (a, c),
            (a, a),
            (c, a),
            (d, b),
            (-d, b),
            (-c, a),
            (-a, a),
            (-a, c),
            (-b, d),
            (-b, -d),
            (-a, -c),
        ]
    )
    tool = s3d.extrude("end window", profile, width, both=True)
    s3d.cut(body, s3d.at(tool, ry=90, on=s3d.grid(1, 2, py=pitch)))


def top_groove(body, width, height, diameter, pitch):
    tool = s3d.extrude("top groove", s3d.slot(pitch + diameter, diameter), width, both=True)
    s3d.cut(body, s3d.at(tool, rx=90, rz=90, z=height / 2 - diameter / 2))
    tool = s3d.extrude("open groove", s3d.rect(pitch + diameter, diameter), width, both=True)
    s3d.cut(body, s3d.at(tool, rx=90, rz=90, z=height / 2))


def lower_slot(body, width, pitch, diameter, z):
    tool = s3d.extrude("lower slot", s3d.slot(pitch + diameter, diameter), width, both=True)
    s3d.cut(body, s3d.at(tool, rx=90, rz=90, z=z))


def wheel_spacer(name):
    ob = s3d.extrude(name, s3d.circle(8.1), 6.36, both=True)
    s3d.hole(ob, 5.4)
    return s3d.at(ob)


def lower_guide_rail(name, length=485, width=20, height=20, bore_d=4.2):
    body = s3d.extrude(name, s3d.rect(width, height), length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    slot = s3d.extrude("slot", s3d.rect(width * 0.42, height * 0.34), length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    for y in (-width * 0.34, width * 0.34):
        for z in (-height * 0.34, height * 0.34):
            body = s3d.cut(body, s3d.at(s3d.copy(slot), y=y, z=z))
    bore = s3d.extrude("bore", s3d.circle(bore_d), length, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    return s3d.cut(body, bore)


def guide_wheel(
    name,
    diameter=23.61,
    height=11.1,
    bore_d=5,
    root_d=18.78,
    hub_d=8.5,
    rim_d=16,
    recess_d=13.5,
    land=0.25,
    recess_depth=0.475,
    bevel=0.2,
):
    r = diameter / 2
    root = root_d / 2
    h = height / 2
    floor = h - recess_depth
    flank = r - root
    peak = floor - flank
    hub = hub_d / 2
    rim = rim_d / 2
    recess = recess_d / 2
    upper = [
        (root, 0),
        (r, peak - land),
        (r, peak),
        (root, floor),
        (rim, floor),
        (rim, h - bevel),
        (rim - bevel, h),
        (recess + bevel, h),
        (recess, h - bevel),
        (recess, floor),
        (hub, floor),
        (hub, h - bevel),
        (hub - bevel, h),
        (0, h),
    ]
    lower = [(x, -z) for x, z in reversed(upper)]
    wheel = s3d.revolve(name, lower + upper[1:])
    return axle_bore(wheel, bore_d, bevel)


def axle_bore(wheel, diameter, bevel):
    wheel = s3d.hole(wheel, diameter, on=s3d.bbox(wheel, "+Z"), csk=(diameter + 2 * bevel, 90))
    return s3d.hole(wheel, diameter, on=s3d.bbox(wheel, "-Z"), csk=(diameter + 2 * bevel, 90))


def carriage_plate(name, w=100, d=90, t=3.18):
    plate = s3d.extrude(name, s3d.rect(w, d, r=4), t, both=True)
    s3d.hole(plate, 7.14, on=s3d.grid(2, 1, 70.4, 0).move(y=-30.1))
    s3d.hole(plate, 5.4, on=(-35.2, 30.1))
    s3d.hole(plate, 5.4, on=(35.2, 30.1))
    s3d.hole(plate, 9.53, on=(0, 0))
    s3d.hole(plate, 2, on=s3d.grid(2, 2, 10, 14.5).move(x=-40.2))
    s3d.hole(plate, 2, on=s3d.grid(2, 2, 10, 14.5).move(x=35.2))
    return plate
