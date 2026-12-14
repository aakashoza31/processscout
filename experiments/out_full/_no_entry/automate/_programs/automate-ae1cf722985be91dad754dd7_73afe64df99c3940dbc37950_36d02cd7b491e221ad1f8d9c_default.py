import math
import sand3d as s3d


def screw_clamp():
    fixed_block = fixed_block_body()
    washer_carriage = carriage(fixed_block, "washer_carriage", x=-0.01, y=0.03, z=104.95, ry=-90, rz=-180)
    part_a_body = sliding_spinning_body(fixed_block, "part_a_body", x=-0.01, y=0.03, z=79.95, ry=90)
    adjusting_nut = sliding_spinning_nut(washer_carriage, "adjusting_nut", z=-1, ry=90)
    clamp_bolt = sliding_spinning_bolt(part_a_body, "clamp_bolt", z=-50, ry=-90, rz=-180)
    return s3d.assembly("screw_clamp", fixed_block, washer_carriage, part_a_body, adjusting_nut, clamp_bolt)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    washer_carriage = s3d.at(washer_carriage_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", washer_carriage, frame, kind="prismatic", range=(-43.6, 43.6))
    s3d.joint(f"{name}_spin", washer_carriage, frame_2, kind="continuous")
    return washer_carriage


def sliding_spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    part_a_body = s3d.at(part_a_body_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", part_a_body, frame, kind="prismatic", range=(-15.9, 15.5))
    s3d.joint(f"{name}_spin", part_a_body, frame_2, kind="continuous")
    return part_a_body


def sliding_spinning_nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    adjusting_nut = s3d.at(adjusting_nut_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", adjusting_nut, frame, kind="prismatic", range=(-2.5, 2.5))
    s3d.joint(f"{name}_spin", adjusting_nut, frame_2, kind="continuous")
    return adjusting_nut


def sliding_spinning_bolt(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    clamp_bolt = s3d.at(clamp_bolt_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", clamp_bolt, frame, kind="prismatic", range=(-29.2, 29.6))
    s3d.joint(f"{name}_spin", clamp_bolt, frame_2, kind="continuous")
    return clamp_bolt


def fixed_block_body():
    piece = s3d.transform(clamp_block("fixed_block_piece"), z=52.45, x=-0.01, y=0.03)
    return s3d.group("fixed_block", piece)


def washer_carriage_body(name):
    piece = s3d.transform(washer(f"{name}_piece"), z=-0.5)
    return s3d.group(name, piece)


def part_a_body_body(name):
    piece = s3d.transform(clamp_carrier(f"{name}_piece"), x=0.2, z=-22.5)
    return s3d.group(name, piece)


def adjusting_nut_body(name):
    piece = s3d.transform(nut(f"{name}_piece"), z=-2.5)
    return s3d.group(name, piece)


def clamp_bolt_body(name):
    piece = s3d.transform(bolt(f"{name}_piece"), z=-40.61)
    return s3d.group(name, piece)


def clamp_block(
    name, w=102.16, length=414.11, h=105, bore_d=110.82, flange=25, pilot_d=8.1, opening_low=-106.15, opening_high=97.89
):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = window(body, w, opening_low, opening_high, h - 2 * flange)
    body = saddle_bore(body, bore_d, flange, h)
    body = pilot_hole(body, pilot_d, flange)
    return body


def window(body, w, low, high, height):
    tool = s3d.extrude("window", s3d.rect(w, high - low), height, both=True)
    return s3d.cut(body, s3d.at(tool, y=(high + low) / 2))


def saddle_bore(body, diameter, depth, height):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1)))


def pilot_hole(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))


def washer(name):
    ob = s3d.extrude(name, s3d.circle(15), 1, both=True)
    s3d.hole(ob, 8)
    return s3d.at(ob)


def bolt(name, shaft_d=8, shaft_l=63.57, head_d=11.95, head_h=5, thread_l=22.125, pitch=1):
    shaft = s3d.at(s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True), z=8.82)
    head = s3d.at(s3d.extrude("head", s3d.polygon(6, head_d), head_h, both=True), z=43.11)
    threaded = s3d.at(s3d.thread("thread", shaft_d, thread_l, pitch), z=-45.09)
    s3d.join(shaft, head, threaded)
    return shaft


def nut(name, w=10, d=11.55, h=5, bore_d=8):
    body = s3d.extrude(name, s3d.polygon(6, d), h)
    s3d.at(body, rz=90, z=-h / 2)
    s3d.hole(body, bore_d)
    return body


def clamp_carrier(
    name,
    diameter=70.94,
    height=65,
    bore_d=8.1,
    pin_d=7.48,
    pin_x=0.87,
    pin_y=20.13,
    sides=21,
    pin_h=10,
    recess_depth=5,
    recess_d=12,
):
    radius = diameter / (2 * math.cos(90 / sides * math.pi / 180))
    center_x = -radius * (1 - math.cos(math.pi / sides)) / 2
    body = s3d.at(
        s3d.extrude(name, s3d.polygon(sides, 2 * radius), height - pin_h, both=True), x=center_x, z=-pin_h / 2
    )
    bore(body, bore_d, recess_d, recess_depth, center_x)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_h), x=pin_x, y=pin_y, z=height / 2 - pin_h)
    return s3d.join(body, pin)


def bore(body, diameter, recess_d, recess_depth, center_x):
    s3d.hole(body, diameter, on=s3d.bbox(body, "+Z").move(x=center_x))
    s3d.hole(body, recess_d, depth=recess_depth, on=s3d.bbox(body, "-Z").move(x=center_x))
