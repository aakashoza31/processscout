import sand3d as s3d


def drill_press():
    part_a = part_a_body()
    spindle_carriage = carriage(part_a, "spindle_carriage", x=-57.75, y=-0.02, z=10.04, ry=-90, rz=-180)
    return s3d.assembly("drill_press", part_a, spindle_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    spindle_carriage = s3d.at(spindle_carriage_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", spindle_carriage, frame, kind="prismatic", range=(-23.3, 138.7))
    s3d.joint(f"{name}_spin", spindle_carriage, frame_2, kind="continuous")
    return spindle_carriage


def part_a_body():
    a_slotted_base = s3d.transform(slotted_base("part_a_body_piece"), x=-0.02, y=-0.02, z=28.04, rz=180)
    return s3d.group("part_a_body", a_slotted_base)


def spindle_carriage_body(name):
    name_piece = s3d.transform(spindle_sleeve(f"{name}_piece"), z=-70)
    return s3d.group(name, name_piece)


def slotted_base(
    name,
    length=200,
    width=60,
    height=56,
    floor_t=10,
    rail_w=10,
    rail_start=-40,
    slot_start=-20,
    slot_end=80,
    slot_d=10,
    recess_d=42,
    recess_depth=4,
    pin_d=4,
    pin_length=50,
):
    bottom = -height / 2
    floor_top = bottom + floor_t
    base = s3d.at(s3d.box(name, length, width, floor_t), z=bottom)
    base = add_rails(base, length, width, floor_top, floor_t, rail_w, rail_start)
    base = cut_slot(base, slot_start, slot_end, slot_d, floor_top, floor_t)
    pin_x = -length / 2 + width / 2
    base = recess_bore(base, pin_x, floor_top, recess_d, recess_depth)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_length), x=pin_x, z=floor_top - recess_depth)
    return s3d.join(base, pin)


def add_rails(base, length, width, z, h, w, start):
    rail_length = length / 2 - start
    rail = s3d.at(s3d.box("rail", rail_length, w, h), x=(start + length / 2) / 2, y=-(width - w) / 2, z=z)
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    return s3d.join(base, rail, twin)


def cut_slot(base, start, end, d, top, depth):
    return s3d.pocket(base, s3d.slot(end - start + d, d), depth=depth, on=s3d.Frame(((start + end) / 2, 0, top)))


def recess_bore(base, x, top, d, depth):
    return s3d.hole(base, d, depth=depth, on=s3d.Frame((x, 0, top)))


def spindle_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(38.0), 140.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob)
