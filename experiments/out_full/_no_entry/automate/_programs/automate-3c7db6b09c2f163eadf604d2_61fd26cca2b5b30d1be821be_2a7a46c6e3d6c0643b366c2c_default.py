import math
import sand3d as s3d


def printer_hotend_carriage():
    printer_carriage = printer_carriage_body()
    hotend_rotor = hotend(printer_carriage, "hotend_rotor", x=-0.05, y=7.38, z=69.01, rx=-90)
    return s3d.assembly("printer_hotend_carriage", printer_carriage, hotend_rotor)


def hotend(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hotend_rotor = s3d.at(hotend_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hotend_rotor, frame, kind="continuous")
    return hotend_rotor


def printer_carriage_body():
    support = s3d.transform(support_link("printer_carriage_support_link"), x=0.06, y=0.52, z=10.51, rx=180, rz=180)
    bracket = s3d.transform(hotend_mount_bracket("printer_carriage_hotend_mount_bracket"), x=-0.05, y=11.13, z=51.01)
    plate = s3d.transform(
        printer_carriage_plate("printer_carriage_printer_carriage_plate"), x=-0.05, y=11.13, z=26.01, rx=180, rz=180
    )
    return s3d.group("printer_carriage", support, bracket, plate)


def hotend_rotor_body(name):
    piece = s3d.transform(e3d_v6_hotend(f"{name}_piece"), x=0, y=2.18, z=-21.45, rx=90, rz=-90)
    return s3d.group(name, piece)


def support_link(name, length=31.27, width=10.27, height=21.02, thickness=4.6, foot_t=5, pitch=23, bore=4.5):
    cx = 0.36
    cy = -0.89
    bottom = -height / 2
    rear = width / 2
    front = -2.89
    crown_r = 3
    crown_z = height / 2 - crown_r
    left = -pitch / 2 + 0.11
    right = left + pitch
    lr = (length - pitch) / 2 + 0.1
    rr = length - pitch - lr
    foot = make_foot(name, left, right, cy, lr, rr, front, bottom, foot_t)
    s3d.hole(foot, bore, on=s3d.grid(2, 1, pitch).move(x=(left + right) / 2, y=cy))
    outline = s3d.poly(
        [
            (front, bottom + 1),
            (front, crown_z),
            s3d.arc(center=(front + crown_r, crown_z), r=crown_r, start=180, end=90),
            (rear - crown_r, height / 2),
            s3d.arc(center=(rear - crown_r, crown_z), r=crown_r, start=90, end=0),
            (rear, bottom),
            (front + 1, bottom),
        ]
    )
    upright = s3d.extrude("upright", outline, thickness, both=True, on=s3d.Frame((cx, 0, 0), normal=(1, 0, 0)))
    upright = slot_bore(upright, cx + thickness / 2, 1, 5.18, 4.25, 4, thickness)
    braces = make_brace(cx, thickness, front, rear, bottom, foot_t)
    return s3d.join(foot, upright, braces)


def slot_bore(ob, x, y, z, d, travel, depth):
    return s3d.pocket(ob, s3d.slot(d + travel, d), depth=depth, on=s3d.Frame((x, y, z), normal=(1, 0, 0)).turn(rz=90))


def make_foot(name, left, right, cy, lr, rr, front, z, t):
    profile = s3d.poly(
        [
            s3d.arc(center=(left, cy), r=lr, start=90, end=310),
            (-6, front),
            (6.5, front),
            s3d.arc(center=(right, cy), r=rr, start=230, end=450),
        ]
    )
    ob = s3d.extrude(name, profile, t)
    ob = s3d.chamfer(ob, 1, edges="bottom")
    return s3d.at(ob, z=z)


def make_brace(cx, t, front, rear, bottom, rise):
    overlap = 0.01
    inner = cx + t / 2 - overlap
    outer = cx + t / 2 + rise
    profile = s3d.poly(
        [(inner, bottom + overlap), (outer, bottom + overlap), (outer, bottom + rise), (inner, bottom + 2 * rise)]
    )
    half = s3d.extrude("gusset", profile, rear - front, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0)))
    plan = s3d.poly([(inner, front), (outer, front + 3.5), (outer, rear - 2), (inner + 2, rear - 2), (inner, rear)])
    trim = s3d.at(s3d.extrude("gusset_plan", plan, 2 * rise + overlap), z=bottom)
    half = s3d.intersect(half, trim)
    other = s3d.transform(s3d.copy(half), mirror="x", x=2 * cx)
    return [half, other]


def hotend_mount_bracket(
    name, w=45, d=45, h=36, base_t=6, wall_w=38, wall_t=12, wall_y=-1.75, brace_w=19.5, hole_d=4, saddle_d=12, nut_d=8.5
):
    floor = -h / 2 + base_t
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=3), base_t), z=-h / 2)
    wall = s3d.at(s3d.extrude("upright", s3d.rect(wall_w, wall_t, r=2), h - base_t), y=wall_y, z=floor)
    base = s3d.join(base, wall)
    base = add_brace(base, brace_w, wall_y - wall_t / 2, -d / 2 + 3.5, floor, 2)
    base = add_brace(base, brace_w, wall_y + wall_t / 2, d / 2 - 3.5, floor, 2)
    base = saddle(base, saddle_d, wall_y, wall_t, h / 2)
    frames = s3d.ring(4, 16.26, start=45).move(z=floor)
    base = s3d.hole(base, hole_d, on=frames, depth=base_t)
    base = s3d.pocket(base, s3d.polygon(6, nut_d), on=frames, depth=base_t / 2)
    base = s3d.hole(base, 4.25, on=s3d.grid(2, 1, 27, on=s3d.Frame((0, wall_y, h / 2))), depth=17)
    base = nut_slots(base, 27, 7.5, 4, wall_y, wall_t, 11)
    base = s3d.hole(base, 2.7, on=s3d.Frame((-w / 2, -14.15, -h / 2 + base_t / 2), normal=(-1, 0, 0)), depth=base_t)
    return base


def add_brace(ob, width, root, tip, bottom, top):
    profile = s3d.poly([(root, bottom), (tip, bottom), (tip, bottom + 5), (root, top)])
    solid = s3d.at(s3d.extrude("brace", profile, width, both=True), rx=90, rz=90)
    plan = s3d.poly([(-width / 2, root), (width / 2, root), (width / 4, tip), (-width / 4, tip)])
    limit = s3d.at(s3d.extrude("brace_plan", plan, top - bottom), z=bottom)
    return s3d.join(ob, s3d.intersect(solid, limit))


def saddle(ob, diameter, y, thickness, z):
    ob = s3d.hole(ob, diameter + 4, on=s3d.Frame((0, y + thickness / 2, z), normal=(0, 1, 0)), depth=thickness)
    lip = s3d.at(
        s3d.extrude("saddle_lip", s3d.rect(diameter + 8, thickness / 3), diameter / 2), y=y, z=z - diameter / 2
    )
    ob = s3d.join(ob, lip)
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y + thickness / 6, z), normal=(0, 1, 0)), depth=thickness / 3)


def nut_slots(ob, pitch, width, height, y, thickness, z):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, y + thickness / 2, z), normal=(0, 1, 0)))
    return s3d.pocket(ob, s3d.rect(width, height), on=frames, depth=thickness)


def e3d_v6_hotend(
    name, width=26.65, length=62.3, height=22.3, pitch=2.5, fin_t=1, block_w=20, block_l=11.5, block_h=16, mount_d=16
):
    axis_x = width / 2 - height / 2
    first = -11.65
    block_end = -13.65
    block = s3d.at(
        s3d.extrude(name, s3d.rect(block_w, block_l, chamfer=0.5), block_h, both=True),
        x=axis_x - 5.5,
        y=block_end - block_l / 2,
    )
    root = s3d.revolve(
        "tapered barrel",
        s3d.poly([(0, first), (7.25, first), (4.5, first + 10 * pitch + fin_t), (0, first + 10 * pitch + fin_t)]),
    )
    root = s3d.at(root, rx=-90, x=axis_x)
    fins = s3d.at(
        s3d.cylinder("cooling fin", height, fin_t),
        rx=-90,
        on=s3d.grid(1, 11, 0, pitch).move(x=axis_x, y=first + 5 * pitch),
    )
    bridge = axial_shaft("heatbreak", 3, block_end, first, axis_x)
    mount = axial_shaft("mount flange", mount_d, 18.65, 21.65, axis_x)
    end = axial_shaft("end flange", mount_d, 28.15, length / 2, axis_x)
    neck = axial_shaft("mount neck", 12, 14.35, 28.15, axis_x)
    lip = axial_shaft("thin flange", mount_d, 16.65, 17.65, axis_x)
    nozzle = axial_shaft("nozzle hex", 7, -29.15, -26.15, axis_x)
    stem = axial_shaft("nozzle stem", 5, -26.15, -25.15, axis_x)
    tip = s3d.at(s3d.cone("nozzle tip", 1, 2, d2=7), rx=-90, x=axis_x, y=-length / 2)
    body = s3d.join(block, root, fins, bridge, mount, end, neck, lip, nozzle, stem, tip)
    return drill_features(body, axis_x, block_h, length)


def axial_shaft(name, d, start, end, x):
    return s3d.at(s3d.cylinder(name, d, end - start), rx=-90, x=x, y=start)


def drill_features(body, x, block_h, length):
    s3d.hole(body, 6.05, on=s3d.Frame((-4.83, -21.15, block_h / 2)))
    s3d.hole(body, 8, depth=6.5, on=s3d.Frame((x, length / 2, 0), normal=(0, 1, 0)))
    s3d.hole(body, 3, on=s3d.Frame((-13.325, -23.65, 0), normal=(-1, 0, 0)))
    s3d.hole(body, 3, on=s3d.Frame((-13.325, -16.9, 0), normal=(-1, 0, 0)))
    return body


def printer_carriage_plate(
    name,
    w=56,
    d=68,
    t=14,
    channel_pitch=45,
    channel_d=15,
    rim_d=11,
    land=12,
    gap=10,
    slot_w=3.5,
    slot_pitch=16,
    hole_d=4.5,
    relief=16.5,
    cradle_length=24.5,
):
    floor = -t / 2
    top = land + floor
    web = land / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=4), land), z=floor)
    s3d.cut(plate, s3d.at(s3d.extrude("middle relief", s3d.rect(w + 2, relief), land), z=floor + web))
    block = s3d.at(
        s3d.extrude("raised jaw", s3d.rect((w - gap) / 2, relief / 2, chamfer=2), t - web),
        x=-(w + gap) / 4,
        y=2.5 - relief / 4,
        z=floor + web,
    )
    s3d.join(plate, block, s3d.transform(s3d.copy(block), mirror="x"))
    cradle_channels(plate, w, channel_pitch, channel_d, rim_d, cradle_length)
    mounting_holes(plate, hole_d, 23, top)
    strap_slots(plate, slot_w, slot_pitch, channel_pitch, land, floor, web)
    return plate


def cradle_channels(ob, w, pitch, d, rim_d, length):
    frames = s3d.grid(1, 2, 0, pitch).move(x=w / 2, z=4).turn(ry=90)
    s3d.hole(ob, rim_d, on=frames, depth=w)
    frames_inner = s3d.grid(2, 2, 27, pitch).move(z=4).turn(ry=90)
    tool = s3d.extrude("cradle", s3d.circle(d), length, both=True)
    s3d.cut(ob, s3d.at(tool, on=frames_inner))


def mounting_holes(ob, d, pitch, top):
    s3d.hole(ob, d, on=s3d.grid(2, 2, pitch, pitch).move(z=top))


def strap_slots(ob, width, pitch, channel_pitch, land, floor, web):
    frame = s3d.grid(2, 2, pitch, channel_pitch).move(x=-13.25, z=floor + web)
    tool = s3d.extrude("strap clearance", s3d.rect(width, 20), land - web)
    left = s3d.at(tool, on=frame)
    for piece in left:
        s3d.cut(ob, piece, s3d.transform(s3d.copy(piece), mirror="x"))
    ends = s3d.grid(2, 2, pitch, 18).move(x=-13.25, y=-channel_pitch / 2, z=floor)
    end_tool = s3d.extrude("strap end", s3d.rect(width, 1.5), land)
    a = s3d.at(end_tool, on=ends)
    for piece in a:
        twin = s3d.transform(s3d.copy(piece), mirror="x")
        upper = s3d.transform(s3d.copy(piece), mirror="y")
        upper_twin = s3d.transform(s3d.copy(twin), mirror="y")
        s3d.cut(ob, piece, twin, upper, upper_twin)
