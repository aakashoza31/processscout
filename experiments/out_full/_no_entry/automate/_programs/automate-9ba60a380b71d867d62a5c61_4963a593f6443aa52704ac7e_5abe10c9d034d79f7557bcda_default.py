import math
import sand3d as s3d


def electrical_enclosure():
    enclosure = enclosure_body()
    hinge = spinning_hinge(enclosure, "hinge", x=39.92, y=19.93, z=91.45, ry=-90)
    latch = spinning_latch(hinge, "latch", y=11.5, z=-11, rx=-90, ry=-22.88, rz=180)
    hook = spinning_hook(latch, "hook", z=-2.25, rz=70.7)
    return s3d.assembly("electrical_enclosure", enclosure, hinge, latch, hook)


def spinning_hinge(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge = s3d.at(hinge_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge, frame, kind="continuous")
    return hinge


def spinning_latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    latch = s3d.at(latch_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", latch, frame, kind="continuous")
    return latch


def spinning_hook(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hook = s3d.at(hook_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hook, frame, kind="continuous")
    return hook


def enclosure_body():
    gland = s3d.transform(cable_gland("enclosure_cable_gland"), x=-13.58, y=-54.82, z=30.95, rx=180)
    base = s3d.transform(enclosure_base("enclosure_enclosure_base"), x=-10.08, y=38.18, z=63.01)
    cover = s3d.transform(enclosure_cover("enclosure_enclosure_cover"), x=-10.08, y=38.18, z=148.05)
    elbow = s3d.transform(conduit_elbow("enclosure_conduit_elbow"), x=-10.08, y=-38.01, z=56.64, rx=90, rz=180)
    return s3d.group("enclosure", gland, base, cover, elbow)


def hinge_body(name):
    piece = s3d.transform(hinge_leaf(f"{name}_piece"), y=18.25, z=-7.5, rx=180, rz=180)
    return s3d.group(name, piece)


def latch_body(name):
    piece = s3d.transform(latch_arm(f"{name}_piece"), x=1, y=-4.5, z=-6.5, rx=180, rz=180)
    return s3d.group(name, piece)


def hook_body(name):
    piece = s3d.transform(latch_hook(f"{name}_piece"), x=2.75, y=-2.75, z=-4.25, rx=90)
    return s3d.group(name, piece)


def cable_gland(
    name,
    d=55,
    h=47,
    bore_d=32,
    cap=7,
    cx=3.5,
    lug_d=9,
    lug_x=-26.5,
    screw_d=5.3,
    screw_pitch=20,
    cross_d=5.2,
    cross_pitch=43.38,
    cross_z=-5.5,
    nut_d=9.4,
    nut_depth=4.3,
    nut_y=-6.5,
    mouth=-1.5,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h, both=True), x=cx)
    lower_h = h - cap
    bottom = -h / 2
    s3d.hole(body, bore_d, depth=lower_h, on=s3d.Frame((cx, 0, bottom), normal=(0, 0, -1)))
    opening = s3d.at(s3d.box("opening", d, d / 2 - mouth, lower_h), x=cx, y=(d / 2 + mouth) / 2, z=bottom)
    s3d.cut(body, opening)
    lug = s3d.at(s3d.cylinder("lug", lug_d, cap), x=lug_x, z=h / 2 - cap)
    s3d.join(body, lug)
    cap_holes(body, cx, h / 2, cap, screw_d, screw_pitch, lug_x)
    cross_holes(body, cx, cross_pitch, cross_d, cross_z)
    nut_traps(body, cx, cross_pitch, cross_z, nut_d, nut_depth, nut_y, d)
    return body


def cap_holes(body, cx, top, cap, screw_d, pitch, lug_x):
    s3d.hole(body, screw_d, depth=cap, on=s3d.grid(1, 2, 0, pitch).move(x=cx, z=top))
    s3d.hole(body, 12, depth=4, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((cx, 0, top - cap), normal=(0, 0, -1))))
    s3d.hole(body, 4, depth=cap, on=s3d.Frame((lug_x, 0, top)))


def cross_holes(body, cx, pitch, diameter, z):
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, 0, on=s3d.Frame((cx, 0, z), normal=(0, 1, 0))))


def nut_traps(body, cx, pitch, z, diameter, depth, y, d):
    hex_tool = s3d.at(s3d.extrude("nut", s3d.polygon(6, diameter), depth), rx=90, x=pitch / 2, y=y, z=z)
    entry = s3d.at(
        s3d.extrude("entry", s3d.rect(d / 2, diameter * math.sqrt(3) / 2), depth), rx=90, x=pitch / 2 + d / 4, y=y, z=z
    )
    tool = s3d.join(hex_tool, entry)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    s3d.cut(body, s3d.transform(tool, x=cx), s3d.transform(twin, x=cx))


def latch_hook(name, span=10.5, depth=8.5, outer=5, bore=3.5, strap=1, inset=0.5):
    c = (outer - span) / 2
    edge = (span - strap) / 2
    reach = span / 2 - c
    run = depth - inset
    hub = s3d.extrude(name, s3d.circle(outer), depth, both=True)
    hub = s3d.hole(hub, bore)
    hub = s3d.at(hub, x=c, z=c, rx=90)
    upper_web = bar("upper_web", strap, strap, reach, -edge, (depth - strap) / 2, c + reach / 2)
    upper_rail = bar("upper_rail", strap, run, strap, -edge, inset / 2, edge)
    upper_tip = bar("upper_tip", outer, strap, strap, c, -depth / 2 + inset + strap / 2, edge)
    lower_web = bar("lower_web", reach, strap, strap, c + reach / 2, -(depth - strap) / 2, -edge)
    lower_rail = bar("lower_rail", strap, run, strap, edge, -inset / 2, -edge)
    lower_tip = bar("lower_tip", strap, strap, outer, edge, depth / 2 - inset - strap / 2, c)
    return s3d.join(hub, upper_web, upper_rail, upper_tip, lower_web, lower_rail, lower_tip)


def bar(name, width, depth, height, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(width, depth), height, both=True), x=x, y=y, z=z)


def enclosure_base(name, w=100.03, d=80.03, h=126.11, wall=6, rim_h=10, neck_h=8, corner=5):
    top = h / 2
    shoulder = top - rim_h - neck_h
    body = ring_wall(name, w, d, wall, corner, h - neck_h - rim_h, -h / 2)
    neck = ring_wall("neck", w - 2 * corner, d - 2 * corner, wall / 2, corner, neck_h, shoulder)
    rim = ring_wall("rim", w - 3, d - 3, wall + 0.5, corner, rim_h, top - rim_h)
    body = s3d.join(body, neck, rim)
    body = inner_shoulder(body, w, d, wall, corner, shoulder)
    body = lower_opening(body, w, d, h, wall)
    return side_holes(body, w, top - 36, 4)


def ring_wall(name, w, d, t, r, height, z):
    ob = s3d.extrude(name, s3d.rect(w, d, r=r), height)
    inner = s3d.extrude("inside", s3d.rect(w - 2 * t, d - 2 * t, r=r), height + 2)
    return s3d.at(s3d.cut(ob, s3d.at(inner, z=-1)), z=z)


def inner_shoulder(ob, w, d, t, r, z):
    outer = s3d.extrude("shoulder", s3d.rect(w, d, r=r), t)
    inner = s3d.loft(
        "taper", s3d.station(0, w - 2 * t, d - 2 * t, n=20), s3d.station(t, w - 2 * t - 4, d - 2 * t - 4, n=20)
    )
    shoulder = s3d.cut(outer, inner)
    return s3d.join(ob, s3d.at(shoulder, z=z - t))


def lower_opening(ob, w, d, h, t):
    profile = s3d.poly(
        [
            (-d / 2 - 1, -h / 2 - 1),
            (d / 2 + 1, -h / 2 - 1),
            (d / 2 + 1, -h / 2),
            (d / 2, -h / 2),
            (d / 2 - t, -h / 2 + 23),
            (15, -h / 2 + 23),
            (-d / 2 - 1, -h / 2 + 58),
        ]
    )
    tool = s3d.extrude("lower clearance", profile, w + 2, both=True)
    return s3d.cut(ob, s3d.at(tool, rx=90, rz=90))


def side_holes(ob, w, z, diameter):
    frame = s3d.Frame((w / 2, 0, z), normal=(1, 0, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, 36, on=frame))
    return ob


def enclosure_cover(name, w=103, d=83, h=52):
    wall = 3
    flange_h = 8
    roof = 3
    body_w = w - 5
    body_d = d - 5
    outer = s3d.extrude(name, s3d.rect(body_w, body_d, r=4), h - flange_h, both=True)
    outer = s3d.at(outer, z=flange_h / 2)
    flange = s3d.extrude("flange", s3d.rect(w, d, r=5), flange_h, both=True)
    flange = s3d.at(flange, z=-h / 2 + flange_h / 2)
    cover = s3d.join(outer, flange)
    inner = s3d.extrude("cavity", s3d.rect(body_w - 2 * wall, body_d - 2 * wall, r=2), h - roof, both=True)
    inner = s3d.at(inner, z=-roof / 2)
    cover = s3d.cut(cover, inner)
    notch = s3d.extrude("notch", s3d.rect(12, 12), flange_h, both=True)
    notch = s3d.at(notch, x=-body_w / 2, y=-d / 2 + 2, z=-h / 2 + flange_h / 2)
    cover = s3d.cut(cover, notch)
    s3d.hole(
        cover,
        10,
        depth=wall,
        on=[
            s3d.Frame((0, -body_d / 2, -12.42), normal=(0, -1, 0)),
            s3d.Frame((0, body_d / 2, -12.42), normal=(0, 1, 0)),
        ],
    )
    return cover


def hinge_leaf(
    name,
    width=16,
    length=46.5,
    height=15,
    plate_t=4,
    ear_t=6,
    pitch=20.5,
    crown_d=8,
    pivot_d=3.2,
    lower_d=3.3,
    fixing_d=4.3,
    end_radius=5,
    slot_t=2.5,
    nut_flat=5.65,
):
    bottom = -height / 2
    deck = bottom + plate_t
    crown_z = height / 2 - crown_d / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, length, r=end_radius), plate_t), z=bottom)
    base = bevel_bridge(base, width, deck, pitch - ear_t, ear_t / 2)
    ear = make_ear(width, deck, crown_z, crown_d, ear_t)
    ear = s3d.at(ear, y=pitch / 2)
    ear = drill_ear(ear, crown_z, pivot_d, lower_d, ear_t, pitch, slot_t, nut_flat, width)
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    base = s3d.join(base, ear, twin)
    base = s3d.hole(base, fixing_d, on=s3d.grid(1, 2, 0, length - 2 * end_radius))
    return base


def make_ear(width, deck, crown_z, crown_d, thickness):
    radius = crown_d / 2
    angle = 25
    x = radius * math.cos(math.radians(angle))
    z = crown_z + radius * math.sin(math.radians(angle))
    outline = s3d.poly(
        [
            (-width / 2, deck),
            (width / 2, deck),
            (width / 2, -2.09),
            s3d.arc(center=(3, -2.09), r=5, start=0, end=60),
            s3d.arc(center=(8.78, 6.07), r=5, start=220, end=205),
            (x, z),
            s3d.arc(center=(0, crown_z), r=radius, start=angle, end=180 - angle),
            (-width / 2, deck),
        ]
    )
    return s3d.at(s3d.extrude("ear", outline, thickness, both=True), rx=90)


def drill_ear(ear, crown_z, pivot_d, lower_d, thickness, pitch, slot_t, nut_flat, width):
    face = s3d.Frame((0, pitch / 2 + thickness / 2, crown_z), (0, 1, 0))
    ear = s3d.hole(ear, pivot_d, on=face)
    bore_x = width / 4
    bore_z = -0.5
    ear = s3d.hole(ear, lower_d, on=s3d.Frame((bore_x, pitch / 2 + thickness / 2, bore_z), (0, 1, 0)))
    radius = nut_flat / math.sqrt(3)
    recess = s3d.poly(
        [
            (bore_x - radius, bore_z),
            (bore_x - radius / 2, bore_z + nut_flat / 2),
            (width, bore_z + nut_flat / 2),
            (width, bore_z - nut_flat / 2),
            (bore_x - radius / 2, bore_z - nut_flat / 2),
        ]
    )
    slot = s3d.at(s3d.extrude("nut_slot", recess, slot_t, both=True), rx=90, y=pitch / 2)
    return s3d.cut(ear, slot)


def bevel_bridge(base, width, deck, span, bevel):
    profile = s3d.poly([(width / 2 - bevel, deck), (width / 2, deck - bevel), (width / 2, deck)])
    tool = s3d.at(s3d.extrude("bridge_bevel", profile, span, both=True), rx=90)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(base, tool, twin)


def latch_arm(
    name,
    length=50,
    width=18,
    thickness=13,
    nose_radius=6,
    hook_wall=5,
    window_left=-3,
    window_right=5,
    window_height=8.5,
    bore_d=3.5,
    skin=2.25,
):
    half = length / 2
    top = width / 2
    profile = s3d.poly(
        [
            (-half, top - 3.36),
            s3d.arc(center=(-half + 1, top - 3.36), r=1, start=180, end=245),
            (-14, 0),
            (18, 0),
            s3d.arc(center=(18, -2), r=2, start=90, end=0),
            (half - hook_wall, -top + 1),
            (half - hook_wall + 1, -top),
            (half - 1, -top),
            (half, -top + 1),
            (half, 3),
            s3d.arc(center=(half - nose_radius, 3), r=nose_radius, start=0, end=90),
            (-half + 2, top),
            s3d.arc(center=(-half + 2, top - 2), r=2, start=90, end=180),
            (-half, top - 3.36),
        ]
    )
    part = s3d.extrude(name, profile, thickness, both=True)
    part = window_cut(part, window_left, window_right, top, window_height, hook_wall)
    part = end_bores(part, bore_d, skin, thickness)
    return part


def window_cut(part, left, right, depth, height, slant):
    profile = s3d.poly(
        [(left - slant, -1), (right, -1), (right, depth + 1), (left, depth + 1), (left, 3), (left - slant, 0)]
    )
    tool = s3d.extrude("window", profile, height, both=True)
    return s3d.cut(part, tool)


def end_bores(part, diameter, skin, thickness):
    s3d.hole(part, diameter, depth=skin, on=s3d.Frame((1, 4.5, thickness / 2)))
    s3d.hole(part, diameter, depth=skin, on=s3d.Frame((1, 4.5, -thickness / 2), normal=(0, 0, -1)))
    s3d.hole(part, 3, depth=2, on=s3d.Frame((-4.2, 2.4, thickness / 2)))
    return part


def conduit_elbow(
    name,
    width=32,
    span=84.38,
    height=72.38,
    bend=25,
    bore=4.3,
    bore_pitch=16,
    bore_depth=15,
    slot_width=7.16,
    slot_height=3.4,
    slot_inset=5,
    end_chamfer=2,
    datum=3.38,
):
    y_end = -span / 2
    y_axis = span / 2 - width / 2 - datum
    z_top = height / 2
    z_axis = -height / 2 + width / 2 + datum
    part = s3d.wire(name, [(0, y_end, z_axis), (0, y_axis, z_axis), (0, y_axis, z_top)], width, fillet=bend)
    part = s3d.chamfer(part, end_chamfer, edges="start", angle=45)
    return mounting_features(
        part, bore, bore_pitch, bore_depth, slot_width, slot_height, slot_inset, width, y_axis, z_top
    )


def mounting_features(part, diameter, pitch, depth, slot_width, slot_height, inset, width, y, z):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, y, z)))
    part = s3d.hole(part, diameter, depth=depth, on=frames)
    tool = s3d.extrude("nut_slot", s3d.rect(slot_width, width / 2), slot_height)
    tool = s3d.at(tool, y=(pitch - slot_width) / 2 + width / 4, z=z - inset - slot_height)
    other = s3d.transform(s3d.copy(tool), mirror="y")
    tool = s3d.transform(tool, y=y)
    other = s3d.transform(other, y=y)
    return s3d.cut(part, tool, other)
