import sand3d as s3d


def slotted_lever_mechanism():
    fixed_support = fixed_support_body()
    pivot_hub = crank_wheel(fixed_support, "pivot_hub", x=68.11, y=-0.02, z=4.96)
    lever_carriage = slotted_lever(pivot_hub, "lever_carriage", y=10, z=35, ry=90, rz=-90)
    slot_follower = slot_slider(lever_carriage, "slot_follower", x=10, y=-66.28, z=-22, ry=90, rz=90)
    return s3d.assembly("slotted_lever_mechanism", fixed_support, pivot_hub, lever_carriage, slot_follower)


def crank_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_hub = s3d.at(pivot_hub_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivot_hub, frame, kind="continuous")
    return pivot_hub


def slotted_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    lever_carriage = s3d.at(lever_carriage_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", lever_carriage, frame, kind="prismatic", range=(-3, 3))
    s3d.joint(f"{name}_spin", lever_carriage, frame_2, kind="continuous")
    return lever_carriage


def slot_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    slot_follower = s3d.at(slot_follower_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", slot_follower, frame, kind="prismatic", range=(-83, 74.3))
    s3d.joint(f"{name}_spin", slot_follower, frame_2, kind="continuous")
    return slot_follower


def fixed_support_body():
    bearing_block_piece = s3d.transform(bearing_block("bearing_block_piece"), x=68.11, y=-0.02, z=12.46)
    return s3d.group("fixed_support", bearing_block_piece)


def pivot_hub_body(name):
    pivot_hub_piece = s3d.transform(pivot_wheel(f"{name}_piece"), x=0, y=0, z=17.5, rz=-90)
    return s3d.group(name, pivot_hub_piece)


def lever_carriage_body(name):
    lever_carriage_piece = s3d.transform(slotted_beam(f"{name}_piece"), x=10, y=-70.64, z=-1, rx=180)
    return s3d.group(name, lever_carriage_piece)


def slot_follower_body(name):
    slot_follower_piece = s3d.transform(square_follower(f"{name}_piece"), x=0, y=0, z=12.5)
    return s3d.group(name, slot_follower_piece)


def bearing_block(name, w=20, d=20, h=25, bore_d=4):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d)
    return block


def slotted_beam(name, width=30, length=161.28, thick=2):
    half = length / 2
    shoulder = half - 32
    outline = s3d.poly(
        [(-width / 2, -half), (width / 2, -half), (width / 2, shoulder), (0, half), (-width / 2, shoulder)]
    )
    plate = s3d.extrude(name, outline, thick, both=True)
    tool = s3d.extrude("slot_tool", s3d.slot(20, 4), thick + 2, both=True)
    slots = s3d.at(tool, on=s3d.grid(1, 2, 0, length / 2 - 10.64))
    s3d.cut(plate, slots)
    return plate


def pivot_wheel(name, wheel_d=30, wheel_t=3, shaft_d=5, shaft_l=25, pin_d=4, pin_l=7):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(wheel_d), wheel_t, both=True), z=9)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=-5)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True), x=-10, z=14)
    s3d.join(wheel, shaft, pin)
    return wheel


def square_follower(name):
    return s3d.extrude(name, s3d.rect(4.0, 4.0), 25.0, both=True)
