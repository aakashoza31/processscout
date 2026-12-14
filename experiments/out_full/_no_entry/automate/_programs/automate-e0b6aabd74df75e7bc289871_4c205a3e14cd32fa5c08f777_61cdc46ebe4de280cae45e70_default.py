import sand3d as s3d


def adjustable_v_block_fixture():
    fixed_base = fixed_base_body()
    lower_carriage = height_carriage(fixed_base, "lower_carriage", y=40, z=30)
    upper_carriage = workpiece_locator(lower_carriage, "upper_carriage", z=30, rx=-180)
    return s3d.assembly("adjustable_v_block_fixture", fixed_base, lower_carriage, upper_carriage)


def height_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(lower_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-10, 0))
    return carriage


def workpiece_locator(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block = s3d.at(upper_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", block, frame, kind="prismatic", range=(0, 20))
    return block


def fixed_base_body():
    plate = s3d.transform(mounting_plate("mounting_plate"), z=10)
    return s3d.group("fixed_base", plate)


def lower_carriage_body(name):
    piece = s3d.transform(sliding_carriage(f"{name}_piece"), y=-40, z=-5)
    return s3d.group(name, piece)


def upper_carriage_body(name):
    piece = s3d.transform(v_block(f"{name}_piece"), y=40, z=10, rx=180)
    return s3d.group(name, piece)


def mounting_plate(name, width=100, length=160, height=20, pin_d=10, pin_spacing=80, bevel=0.5):
    plate_t = height / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, length), plate_t), z=-plate_t)
    return add_pins(plate, pin_d, plate_t, pin_spacing, bevel)


def add_pins(plate, diameter, height, spacing, bevel):
    pin = s3d.extrude("pin", s3d.circle(diameter), height)
    s3d.chamfer(pin, bevel, edges="top")
    pins = s3d.at(pin, on=s3d.grid(1, 2, 0, spacing))
    return s3d.join(plate, pins)


def sliding_carriage(name, w=60, length=160, height=30, pin_d=10, pin_h=10, spacing=40, bevel=1):
    plate_h = height - pin_h
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, length), plate_h, both=True), z=-pin_h / 2)
    add_bores(plate, pin_d, pin_h, spacing, bevel)
    pins = make_pins(pin_d, pin_h, spacing, bevel, height / 2 - pin_h)
    return s3d.join(plate, pins)


def add_bores(plate, diameter, depth, spacing, bevel):
    frames = s3d.grid(1, 2, 0, spacing * 2, on=plate.face("bottom"))
    return s3d.hole(plate, diameter, depth=depth, csk=(diameter + 2 * bevel, 90), on=frames)


def make_pins(diameter, height, spacing, bevel, base):
    pin = s3d.extrude("pin", s3d.circle(diameter), height)
    s3d.chamfer(pin, bevel, edges="top")
    return s3d.at(pin, on=s3d.grid(1, 2, 0, spacing * 2), z=base)


def v_block(name, w=60, length=160, h=40, bore_d=10, bore_depth=9, groove_w=40):
    block = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    groove = s3d.extrude("groove", s3d.poly([(-groove_w / 2, h / 2), (groove_w / 2, h / 2), (0, 0)]), length, both=True)
    groove = s3d.at(groove, rx=90)
    s3d.cut(block, groove)
    s3d.hole(block, bore_d, depth=bore_depth, on=s3d.grid(1, 2, 0, 80).move(z=-h / 2))
    return block
