import math
import sand3d as s3d


def hand_winch():
    part_e = part_e_body()
    crank_assembly = crank_arm(part_e, "crank_assembly", y=-53, z=55, rx=90)
    left_drum_support = support(part_e, "left_drum_support", y=-30, z=55, rx=90, ry=30)
    right_drum_support = spinning_support(part_e, "right_drum_support", y=-30, z=55, rx=90, ry=60)
    return s3d.assembly("hand_winch", part_e, crank_assembly, left_drum_support, right_drum_support)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_assembly = s3d.at(crank_assembly_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_assembly, frame, kind="continuous")
    return crank_assembly


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support = s3d.at(left_drum_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", support, frame, kind="continuous")
    return support


def spinning_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spinning_support = s3d.at(right_drum_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spinning_support, frame, kind="continuous")
    return spinning_support


def part_e_body():
    upper_drum_guard_2 = s3d.transform(upper_drum_guard("upper_drum_guard_2"), x=-0.07, y=-15, z=88.96)
    winch_drum_piece = s3d.transform(winch_drum("winch_drum"), y=-15, z=55)
    shaft_collar_1 = s3d.transform(shaft_collar("shaft_collar_1"), y=-48.5, z=55)
    mounting_base_piece = s3d.transform(mounting_base("mounting_base"), y=-15, z=5)
    shaft_collar_2 = s3d.transform(shaft_collar("shaft_collar_2"), y=33.5, z=55, rx=180)
    inner_drum_flange_piece = s3d.transform(inner_drum_flange("inner_drum_flange"), y=-44.56, z=55)
    outer_drum_flange_piece = s3d.transform(outer_drum_flange("outer_drum_flange"), y=22.06, z=55, rz=180)
    lower_drum_guard_3 = s3d.transform(lower_drum_guard("lower_drum_guard_3"), y=-15, z=77.17)
    return s3d.group(
        "part_e_body",
        upper_drum_guard_2,
        winch_drum_piece,
        shaft_collar_1,
        mounting_base_piece,
        shaft_collar_2,
        inner_drum_flange_piece,
        outer_drum_flange_piece,
        lower_drum_guard_3,
    )


def crank_assembly_body(name):
    shaft_bushing_1 = s3d.transform(
        tube(f"{name}_shaft_bushing_1", d=12, length=4, bore=8), x=0, y=0, z=-11, rx=90, rz=-26.45
    )
    crank_spacer_1 = s3d.transform(crank_spacer(f"{name}_crank_spacer_1"), x=0, y=0, z=-75, rx=90, rz=63.55)
    crank_bracket_piece = s3d.transform(crank_bracket(f"{name}_crank_bracket"), x=0, y=0, z=-38, rx=90, rz=63.55)
    crank_shaft_piece = s3d.transform(crank_shaft(f"{name}_crank_shaft"), x=0, y=0, z=-53, rx=90)
    crank_spacer_2 = s3d.transform(crank_spacer(f"{name}_crank_spacer_2"), x=0, y=0, z=-68, rx=90, rz=63.55)
    shaft_bushing_2 = s3d.transform(
        tube(f"{name}_shaft_bushing_2", d=12, length=4, bore=8), x=0, y=0, z=-80, rx=90, rz=-26.45
    )
    shaft_hub_piece = s3d.transform(
        tube(f"{name}_shaft_hub", d=20, length=13, bore=8), x=0, y=0, z=-71.5, rx=90, rz=-26.45
    )
    return s3d.group(
        name,
        shaft_bushing_1,
        crank_spacer_1,
        crank_bracket_piece,
        crank_shaft_piece,
        crank_spacer_2,
        shaft_bushing_2,
        shaft_hub_piece,
    )


def left_drum_support_body(name):
    upper = s3d.transform(upper_drum_guard(f"{name}_upper_drum_guard"), x=33.96, y=0.07, z=-15, rx=-90, rz=-90)
    lower = s3d.transform(lower_drum_guard(f"{name}_lower_drum_guard"), x=22.17, y=0, z=-15, rx=90, rz=90)
    return s3d.group(name, upper, lower)


def right_drum_support_body(name):
    lower = s3d.transform(lower_drum_guard(f"{name}_lower_drum_guard"), x=0, y=-22.17, z=-15, rx=90)
    upper = s3d.transform(upper_drum_guard(f"{name}_upper_drum_guard"), x=0.07, y=-33.96, z=-15, rx=-90, rz=180)
    return s3d.group(name, lower, upper)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def upper_drum_guard(name, w=21.85, length=30, h=12.09, outer_d=80, bore_d=60, axis_x=0.07, axis_z=-33.96):
    blank = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    crown = s3d.at(s3d.extrude("outer_curve", s3d.circle(outer_d), length, both=True), rx=90, x=axis_x, z=axis_z)
    blank = s3d.intersect(blank, crown)
    return drum_bore(blank, bore_d, length, axis_x, axis_z)


def drum_bore(ob, diameter, length, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -length / 2, z), normal=(0, -1, 0)))


def crank_spacer(name, outer_d=23, inner_d=20, length=6, pin_d=1, pin_z=10.75):
    ring = s3d.at(s3d.tube("ring", outer_d, inner_d, length), y=length / 2, rx=90)
    s3d.hole(ring, pin_d, on=s3d.Frame((0, 0, pin_z), normal=(0, 1, 0)))
    return ring


def crank_bracket(name, shaft_d=48, shaft_len=40, bore_d=8, web_width=30, web_height=20, web_length=30):
    radius = shaft_d / 2
    angle = math.degrees(math.asin(web_height / shaft_d))
    chord_half = math.sqrt(radius**2 - (web_height / 2) ** 2)
    cap_profile = s3d.poly(
        [
            (chord_half, web_height / 2),
            s3d.arc(center=(0, 0), r=radius, start=angle, end=180 - angle),
            (-chord_half, web_height / 2),
        ]
    )
    cap = s3d.at(s3d.extrude("cap", cap_profile, shaft_len, both=True), rx=90)
    lower = s3d.transform(s3d.copy(cap), mirror="z")
    web = s3d.extrude(name, s3d.rect(web_width, web_length), web_height, both=True)
    body = s3d.join(web, cap, lower)
    return axle_bore(body, bore_d, web_length)


def axle_bore(body, diameter, length):
    return s3d.hole(body, diameter, on=s3d.Frame(origin=(0, -length / 2, 0), normal=(0, -1, 0)))


def winch_drum(name, outer_d=100, length=40, bore_d=80, shoulder_d=84, shoulder_depth=1.5):
    middle_len = length - 2 * shoulder_depth
    middle = s3d.at(s3d.tube(name, outer_d, bore_d, middle_len), rx=90, y=middle_len / 2)
    end_section = s3d.tube("end_section", outer_d, shoulder_d, shoulder_depth)
    low = s3d.at(s3d.copy(end_section), rx=90, y=length / 2)
    high = s3d.at(end_section, rx=90, y=-length / 2 + shoulder_depth)
    return s3d.join(middle, low, high)


def shaft_collar(name, body_d=14, body_l=8, flange_d=16, flange_t=1, bore_d=8):
    body = s3d.extrude(name, s3d.circle(body_d), body_l, both=True)
    s3d.hole(body, bore_d)
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True)
    s3d.hole(flange, bore_d)
    body = s3d.at(body, rx=90, y=-0.5)
    flange = s3d.at(flange, rx=90, y=4)
    return s3d.join(body, flange)


def mounting_base(name, w=80, d=40, t=10, bore=8, small=3, saddle_d=100, slope=15, hole_x=35, hole_y=10):
    rise = w / 2 * math.tan(math.radians(slope))
    outline = s3d.poly([(-w / 2, -t / 2), (w / 2, -t / 2), (w / 2, 0), (0, rise), (-w / 2, 0)])
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    plate = saddle_cut(plate, saddle_d, d)
    plate = mounting_holes(plate, small, bore, t, hole_x, hole_y)
    return plate


def saddle_cut(plate, diameter, depth):
    tool = s3d.at(s3d.extrude("saddle", s3d.circle(diameter), depth, both=True), rx=90, z=diameter / 2)
    return s3d.cut(plate, tool)


def mounting_holes(plate, small, bore, thickness, x, y):
    frames = s3d.grid(2, 2, 2 * x, 2 * y, on=s3d.Frame((0, 0, thickness / 2)))
    return s3d.hole(plate, small, cbore=(bore, thickness / 2), on=frames)


def crank_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 140.0, both=True), rx=90)


def inner_drum_flange(
    name,
    outer_d=100,
    inner_d=80,
    bridge_w=24,
    bore_d=14,
    rear=-8.44,
    front=10.56,
    web_back=-5.44,
    web_front=-0.44,
    shoulder=4.56,
    step=2,
    lip=1,
    bend_r=10,
    boss_d=30,
    boss_r=3,
):
    r = inner_d / 2
    rim = s3d.revolve(
        name,
        [
            (r, shoulder),
            (outer_d / 2 - step, shoulder),
            (outer_d / 2 - step, shoulder + step),
            (outer_d / 2, shoulder + step),
            (outer_d / 2, front - lip),
            (r + step, front - lip),
            (r + step, front),
            (r, front),
        ],
    )
    bridge = curved_bridge(
        "bridge", r, outer_d / 2 - step, bore_d / 2, boss_d / 2, rear, web_back, web_front, shoulder, bend_r, boss_r
    )
    slab = s3d.at(
        s3d.extrude("bridge_limits", s3d.rect(bridge_w, outer_d), front - rear, both=True), z=(front + rear) / 2
    )
    s3d.intersect(bridge, slab)
    s3d.join(rim, bridge)
    return s3d.at(rim, rx=-90)


def curved_bridge(name, r, outer_r, hole_r, boss_r, rear, back, face, shoulder, bend, fillet_r):
    root = r - (shoulder - face)
    outer_root = outer_r - bend
    profile = s3d.poly(
        [
            (hole_r, rear),
            (boss_r - fillet_r, rear),
            s3d.arc(center=(boss_r, rear), r=fillet_r, start=180, end=90),
            (outer_root, back),
            s3d.arc(center=(outer_root, shoulder), r=bend, start=270, end=360),
            (r, shoulder),
            s3d.arc(center=(root, shoulder), r=shoulder - face, start=0, end=-90),
            (hole_r, face),
        ]
    )
    return s3d.revolve(name, profile)


def lower_drum_guard(name, outer_d=60, inner_d=50, length=40, sweep=110):
    profile = [
        (inner_d / 2, -length / 2),
        (outer_d / 2, -length / 2),
        (outer_d / 2, length / 2),
        (inner_d / 2, length / 2),
    ]
    sector = s3d.revolve(name, profile, angle=sweep)
    sector = s3d.transform(sector, rz=35)
    return s3d.transform(sector, rx=90, z=-22.203)


def outer_drum_flange(
    name, outer_d=100, bore_d=80, depth=34, strap_w=24, wall=5, bend=10, lip=3, pilot_d=14, boss_d=30
):
    front = 18.06
    rear = front - depth
    back = rear + lip
    shoulder = back + bend
    radius = outer_d / 2 - 2
    inner = bore_d / 2
    profile = s3d.poly(
        [
            (0, back),
            (radius - bend, back),
            s3d.arc(center=(radius - bend, shoulder), r=bend, start=-90, end=0),
            (radius, front - lip - 4),
            (inner, front - lip - 4),
            (inner, shoulder),
            s3d.arc(center=(inner - wall, shoulder), r=wall, start=0, end=-90),
            (0, back + wall),
        ]
    )
    strap = s3d.at(s3d.revolve(name, profile), rx=-90)
    clip = s3d.extrude("strap limits", s3d.rect(strap_w, depth * 2), outer_d * 2, both=True)
    strap = s3d.intersect(strap, clip)
    flange = flange_ring(outer_d, bore_d, front, lip)
    s3d.join(strap, flange)
    boss = s3d.at(s3d.cylinder("hub", boss_d, lip), rx=-90, y=rear)
    s3d.join(strap, boss)
    s3d.hole(strap, pilot_d, on=s3d.Frame((0, rear, 0), (0, -1, 0)), depth=lip + wall)
    return strap


def flange_ring(outer_d, bore_d, front, lip):
    ring = s3d.at(s3d.tube("flange", outer_d, bore_d, lip), rx=-90, y=front - lip - 1)
    body = s3d.at(s3d.tube("rim", outer_d - 4, bore_d, lip), rx=-90, y=front - lip * 2 - 1)
    bead = s3d.at(s3d.tube("bead", bore_d + 4, bore_d, 1), rx=-90, y=front - 1)
    return s3d.join(ring, body, bead)
