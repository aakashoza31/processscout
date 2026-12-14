import math
import sand3d as s3d


def flare_pistol():
    receiver = receiver_body()
    slide_carriage = slide_mechanism(receiver, "slide_carriage", y=-1.16, z=91.3, rx=-90)
    sight_mount = sight_bracket(receiver, "sight_mount", x=-0.2, y=72.08, z=101.7, ry=90)
    pin_carrier = retaining_pin(receiver, "pin_carrier", x=-15, y=24.7, z=78.2, ry=-90)
    trigger_lever = trigger_linkage(receiver, "trigger_lever", x=4.5, y=24.7, z=78.2, rx=90, ry=-8.29, rz=90)
    return s3d.assembly("flare_pistol", receiver, slide_carriage, sight_mount, pin_carrier, trigger_lever)


def slide_mechanism(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide_carriage = s3d.at(slide_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slide_carriage, frame, kind="prismatic", range=(-60.1, 9.8))
    return slide_carriage


def sight_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sight_mount = s3d.at(sight_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sight_mount, frame, kind="prismatic", range=(-2.3, 2.7))
    return sight_mount


def retaining_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carrier = s3d.at(pin_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pin_carrier, frame, kind="prismatic", range=(-3, 3))
    return pin_carrier


def trigger_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    trigger_lever = s3d.at(trigger_lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", trigger_lever, frame, kind="continuous")
    return trigger_lever


def receiver_body():
    barrel_pin_piece = s3d.transform(barrel_pin("barrel_pin_piece"), x=0, y=-58.58, z=88.39)
    part_c_piece = s3d.transform(part_c("part_c_piece"), x=0, y=2.85, z=55.75)
    locking_knob_piece = s3d.transform(locking_knob("locking_knob_piece"), x=0, y=81.1, z=91.3)
    return s3d.group("receiver", barrel_pin_piece, part_c_piece, locking_knob_piece)


def slide_carriage_body(name):
    slide_rod_piece = s3d.transform(rod(f"{name}_slide_rod", d=5, length=100), x=0, y=0, z=30, rx=90)
    slide_block_piece = s3d.transform(slide_block(f"{name}_slide_block"), x=0, y=0.06, z=-13, rx=90)
    return s3d.group(name, slide_rod_piece, slide_block_piece)


def sight_mount_body(name):
    piece = s3d.transform(rear_sight(f"{name}_piece"), x=-7.99, y=-5, z=0, ry=90, rz=180)
    return s3d.group(name, piece)


def pin_carrier_body(name):
    piece = s3d.transform(rod(f"{name}_piece", d=2.6, length=30), x=0, y=0, z=-15, rx=90)
    return s3d.group(name, piece)


def trigger_lever_body(name):
    piece = s3d.transform(trigger(f"{name}_piece"), x=-20.95, y=-7.69, z=-4.25, ry=-90, rz=-90)
    return s3d.group(name, piece)


def barrel_pin(name, length=60, width=24.24, height=30.27):
    shaft_d = 9
    flange_d = 25.11
    flange_t = 2
    shaft_len = length - 14.5
    bore_d = 5.6
    tube = s3d.at(s3d.extrude("tube", s3d.circle(shaft_d), shaft_len, both=True), rx=90, z=2.91, y=5.75)
    flange_round = s3d.at(s3d.extrude("flange_round", s3d.circle(flange_d), flange_t, both=True), rx=90, z=2.59, y=-18)
    flange_tail = s3d.at(
        s3d.extrude("flange_tail", s3d.rect(width, 12.59), flange_t, both=True), rx=90, y=-18, z=-8.855
    )
    rear = s3d.at(s3d.extrude("rear_stub", s3d.circle(shaft_d), 11, both=True), rx=90, y=-24.5, z=2.91)
    plate = s3d.at(s3d.extrude("end_plate", s3d.rect(9, 18), 1.5, both=True), rx=90, y=29.25, z=2.91)
    part = s3d.join(tube, flange_round, flange_tail, rear, plate)
    bore = s3d.at(s3d.extrude("bore_tool", s3d.circle(bore_d), length, both=True), rx=90, y=0, z=2.91)
    s3d.cut(part, bore)
    return part


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def part_c(
    name,
    w=30.06,
    length=156.56,
    height=111.49,
    barrel_d=26.07,
    grip_d=27.52,
    bottom=-50.92,
    deck=15.5,
    axis_z=35.55,
    window_start=-31.46,
    window_end=38.74,
):
    r = barrel_d / 2
    shoulder = axis_z + 2.32
    flat = w / 2 - r
    br = 5
    bx = w / 2 - br
    outline = s3d.poly(
        [
            (-bx, deck),
            (bx, deck),
            s3d.arc(center=(bx, deck + br), r=br, start=270, end=360),
            (w / 2, shoulder),
            s3d.arc(center=(flat, shoulder), r=r, start=0, end=90),
            (-flat, shoulder + r),
            s3d.arc(center=(-flat, shoulder), r=r, start=90, end=180),
            (-w / 2, deck + br),
            s3d.arc(center=(-bx, deck + br), r=br, start=180, end=270),
        ]
    )
    receiver = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    grip_depth = grip_d + 13.48
    grip = s3d.loft(
        "grip", s3d.station(bottom, w, grip_depth, y=grip_depth, n=2.5), s3d.station(deck, w, grip_depth, y=19, n=2.5)
    )
    s3d.join(receiver, grip)
    add_guard(receiver, deck)
    cut_window(receiver, start=window_start, end=window_end, low=26.55, high=44.55, width=w)
    lower_slot = s3d.at(s3d.extrude("rail_slot", s3d.rect(9, 60), 26.55 - deck), y=4.24, z=deck)
    s3d.cut(receiver, lower_slot)
    s3d.hole(receiver, 9, on=s3d.Frame((0, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(receiver, 15, depth=10, on=s3d.Frame((0, length / 2, axis_z), (0, 1, 0)))
    s3d.hole(receiver, 2.6, on=s3d.Frame((w / 2, 21.84, 22.46), (1, 0, 0)))
    add_sight(receiver, length, height, shoulder + r)
    notch_profile = s3d.poly([(59, shoulder + r), (65, 44.55), (69, 44.55), (69, height / 2), (59, height / 2)])
    notch = s3d.at(s3d.extrude("notch", notch_profile, w * 2, both=True), rx=90, rz=90)
    s3d.cut(receiver, notch)
    trigger_void = s3d.at(s3d.extrude("trigger_relief", s3d.rect(12, 30), deck + 2.35), y=19, z=-2.35)
    s3d.cut(receiver, trigger_void)
    return receiver


def cut_window(ob, start, end, low, high, width):
    tool = s3d.at(s3d.extrude("window", s3d.rect(width * 2, end - start), high - low), y=(start + end) / 2, z=low)
    s3d.cut(ob, tool)


def add_guard(ob, deck, back=-47.81, base=-13.32, t=4.5):
    outline = s3d.poly(
        [
            (back, deck),
            (back, base + t),
            (back + t, base),
            (10, base),
            (10, base + t),
            (back + 2 * t, base + t),
            s3d.tangent_arc((back + t, base + 2 * t)),
            (back + t, deck),
        ]
    )
    guard = s3d.extrude("guard", outline, 12, both=True)
    guard = s3d.at(guard, rx=90, rz=90)
    s3d.join(ob, guard)


def add_sight(ob, length, height, roof, t=2.6):
    sight = s3d.at(s3d.box("sight", t, t * 2, height / 2 - roof), y=-length / 2 + t, z=roof)
    s3d.join(ob, sight)


def rear_sight(
    name, width=25, depth=10, height=15.98, base_height=5, web_depth=4.9, top_width=7.4, bore_d=7, bore_z=2.08
):
    bottom = -height / 2
    ledge = bottom + base_height
    shoulder = -depth / 2 + web_depth
    base = sloping_base(name, width, depth, bottom, ledge, shoulder)
    outline = s3d.poly(
        [(-width / 2, ledge), (width / 2, ledge), (top_width / 2, height / 2), (-top_width / 2, height / 2)]
    )
    web = s3d.at(s3d.extrude("web", outline, web_depth, both=True), rx=90, y=-depth / 2 + web_depth / 2)
    sight = s3d.join(base, web)
    s3d.hole(sight, bore_d, on=s3d.Frame((0, shoulder, bore_z), (0, 1, 0)))
    return sight


def sloping_base(name, width, depth, bottom, ledge, shoulder):
    profile = s3d.poly([(-depth / 2, bottom), (depth / 2, bottom), (shoulder, ledge), (-depth / 2, ledge)])
    return s3d.at(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)


def slide_block(name, w=30, d=26, h=17.5, corner=1.4, pilot=5, counter=9, bore_length=10, cross=2, bore_z=0.06):
    body = rounded_block(name, w, d, h, corner)
    body = stepped_bore(body, pilot, counter, bore_length, d / 2, bore_z)
    body = cross_holes(body, w, cross, bore_length, bore_z)
    return body


def rounded_block(name, w, d, h, r):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)


def stepped_bore(ob, pilot, counter, length, end, z):
    frame = s3d.Frame((0, end, z), normal=(0, 1, 0))
    return s3d.hole(ob, pilot, depth=2 * length, cbore=(counter, length), on=frame)


def cross_holes(ob, width, diameter, length, z):
    right = s3d.Frame((width / 2, 0, z), normal=(1, 0, 0))
    left = s3d.Frame((-width / 2, diameter, z), normal=(-1, 0, 0))
    ob = s3d.hole(ob, diameter, depth=length, on=s3d.grid(2, 1, 3 * diameter, on=right))
    return s3d.hole(ob, diameter, depth=length, on=s3d.grid(2, 1, 5 * diameter, on=left))


def locking_knob(name, width=24.19, depth=15, height=23.02, bore_d=7, shaft_d=15, shaft_length=10):
    head_depth = depth - shaft_length
    angle = math.atan(2 * height / width - math.sqrt(3))
    diameter = width / math.cos(angle)
    head = s3d.extrude(name, s3d.polygon(6, diameter), head_depth, both=True)
    head = s3d.at(head, rx=90)
    head = s3d.transform(head, ry=-math.degrees(angle), y=shaft_length / 2)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), rx=90, y=depth / 2 - head_depth)
    head = s3d.join(head, shaft)
    return drill_bore(head, bore_d, depth)


def drill_bore(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0)))


def trigger(
    name,
    width=8.5,
    length=47.2,
    height=27.11,
    beam_bottom=5.1,
    beam_top=10.28,
    step_y=9.88,
    nose_y=20.95,
    nose_z=7.69,
    nose_d=5.33,
    hole_d=2.67,
    stem_y=-15.66,
    foot_y=-20.66,
    foot_z=-8.19,
    foot_d=10,
    relief_y=-25.95,
    relief_z=-7.75,
    detent_y=-6.38,
    detent_z=5.07,
    detent_d=3.25,
):
    r = foot_d / 2
    profile = s3d.poly(
        [
            (-length / 2, beam_top),
            (-nose_d * 2, beam_top),
            (step_y, height / 2),
            (step_y, beam_top),
            (nose_y, nose_z + nose_d / 2),
            s3d.arc(center=(nose_y, nose_z), r=nose_d / 2, start=90, end=-90),
            (detent_y + detent_d / 2, beam_bottom),
            (detent_y + detent_d / 2, detent_z),
            s3d.arc(center=(detent_y, detent_z), r=detent_d / 2, start=0, end=-180),
            (detent_y - detent_d / 2, beam_bottom),
            (stem_y, beam_bottom),
            (stem_y, foot_z),
            s3d.arc(center=(foot_y, foot_z), r=r, start=0, end=-80),
            (-nose_y, -height / 2),
            (relief_y + r * math.cos(math.radians(40)), relief_z - r * math.sin(math.radians(40))),
            s3d.arc(center=(relief_y, relief_z), r=r, start=-40, end=0),
            (-nose_y, beam_bottom),
            (-length / 2, beam_bottom),
        ]
    )
    part = s3d.extrude(name, profile, width, both=True)
    part = s3d.transform(part, rx=90, rz=90)
    return pivot_bore(part, hole_d, width, nose_y, nose_z)


def pivot_bore(part, diameter, width, y, z):
    return s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, z), normal=(1, 0, 0)))
