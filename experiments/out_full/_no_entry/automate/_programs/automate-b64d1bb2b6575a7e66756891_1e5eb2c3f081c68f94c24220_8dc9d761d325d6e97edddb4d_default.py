import math
import sand3d as s3d


def pump_action_shotgun():
    part_a = part_a_body()
    receiver_carriage = carriage(part_a, "receiver_carriage", x=4.74, z=102.64, ry=-90)
    return s3d.assembly("pump_action_shotgun", part_a, receiver_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    receiver_grip = s3d.at(receiver_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", receiver_grip, frame, kind="prismatic", range=(-200.5, 0))
    return receiver_grip


def part_a_body():
    pump_tube_piece = pump_tube("pump_tube")
    pump_tube_piece = s3d.transform(pump_tube_piece, x=97.24, y=0, z=102.64, rz=-90)
    return s3d.group("part_a_body", pump_tube_piece)


def receiver_carriage_body(name):
    receiver_carriage_piece = receiver_grip(f"{name}_piece")
    receiver_carriage_piece = s3d.transform(receiver_carriage_piece, x=-40.07, y=0, z=105, ry=90)
    return s3d.group(name, receiver_carriage_piece)


def pump_tube(
    name,
    length=215,
    width=40,
    height=45,
    bore_d=20,
    inlet_d=30,
    relief_d=35.3,
    outlet_d=28,
    inlet_depth=15,
    outlet_depth=30,
    lower_bevel=5,
    upper_bevel=3.5,
    upper_drop=12,
):
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-width / 2, -height / 2 + lower_bevel),
                (-width / 2 + lower_bevel, -height / 2),
                (width / 2 - lower_bevel, -height / 2),
                (width / 2, -height / 2 + lower_bevel),
                (width / 2, height / 2 - upper_drop),
                (width / 2 - upper_bevel, height / 2),
                (-width / 2 + upper_bevel, height / 2),
                (-width / 2, height / 2 - upper_drop),
            ]
        ),
        length,
        both=True,
    )
    body = s3d.at(body, rx=90)
    body = axial_bores(body, bore_d, outlet_d, outlet_depth)
    return inlet_relief(body, inlet_d, relief_d, inlet_depth, length)


def axial_bores(body, bore_d, outlet_d, outlet_depth):
    body = s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return s3d.hole(body, outlet_d, depth=outlet_depth, on=s3d.bbox(body, "+Y"))


def inlet_relief(body, inlet_d, relief_d, depth, length):
    a = math.degrees(math.acos(inlet_d / (2 * relief_d)))
    profile = s3d.poly(
        [
            s3d.arc(r=inlet_d / 2, start=-60, end=60),
            s3d.arc(r=relief_d / 2, start=a, end=180 - a),
            s3d.arc(r=inlet_d / 2, start=120, end=240),
            s3d.arc(r=relief_d / 2, start=180 + a, end=360 - a),
        ]
    )
    return s3d.pocket(body, profile, depth=depth, on=s3d.bbox(body, "-Y"))


def receiver_grip(
    name,
    length=210.02,
    depth=40.02,
    height=125.16,
    receiver_end=90,
    floor=17.57,
    roof=62.57,
    bore_z=40.07,
    grip_depth=30,
    vent_pitch=12,
    vent_d=12,
):
    rear = -length / 2
    section = s3d.poly(
        [
            (-depth / 2, floor + 5),
            (-depth / 2, roof - 12),
            (-depth / 2 + 3.5, roof),
            (depth / 2 - 3.5, roof),
            (depth / 2, roof - 12),
            (depth / 2, floor + 5),
            (depth / 2 - 5, floor),
            (-depth / 2 + 5, floor),
        ]
    )
    part = s3d.at(s3d.extrude(name, section, receiver_end - rear), rx=90, rz=90, x=rear)
    grip_profile = s3d.poly(
        [
            (-72, floor),
            s3d.arc(center=(-72, 0.57), r=17, start=90, end=0),
            (-70, -55),
            (-68, -height / 2),
            (-29, -height / 2),
            (-23, -58),
            (-23, -51),
            (-18, -42),
            (-19, -33),
            (-13, -22),
            (-15, -17),
            (-15, 12),
            (-9, floor),
        ]
    )
    grip = s3d.at(s3d.extrude("grip", grip_profile, grip_depth, both=True), rx=90)
    part = s3d.join(part, grip)
    part = trigger_guard(part, floor)
    muzzle = s3d.at(s3d.cylinder("muzzle", 30, length / 2 - receiver_end), ry=90, x=receiver_end, z=bore_z)
    part = s3d.join(part, muzzle)
    part = receiver_void(part, rear, receiver_end, bore_z, floor)
    part = grip_opening(part, grip_depth, height, floor)
    vent_frame = s3d.Frame((61, -depth / 2, floor + vent_pitch), normal=(0, -1, 0))
    s3d.pocket(part, s3d.polygon(6, vent_d), depth=depth + 1, on=s3d.grid(4, 1, vent_pitch, on=vent_frame))
    return part


def receiver_void(part, rear, end, z, floor):
    s3d.hole(part, 20, on=s3d.Frame((end + 16, 0, z), normal=(1, 0, 0)), depth=end + 16 - 15)
    tool = s3d.at(s3d.extrude("channel", s3d.rect(120, 20), 25), x=rear + 60, z=27.57)
    part = s3d.cut(part, tool)
    tool = s3d.at(s3d.extrude("bottom_slot", s3d.rect(end + 15, 6), 8), x=(end - 15) / 2, z=floor)
    return s3d.cut(part, tool)


def grip_opening(part, depth, height, floor):
    opening = s3d.poly([(-47, -6), (-27, -6), (-37, -45), (-57, -45)])
    tool = s3d.at(s3d.extrude("grip_window", opening, depth + 2, both=True), rx=90)
    part = s3d.cut(part, tool)
    s3d.hole(part, 6.15, on=s3d.Frame((-50.99, -depth / 2, 14.16), normal=(0, -1, 0)))
    s3d.hole(part, 6, on=s3d.Frame((-47.52, -depth / 2, -50.43), normal=(0, -1, 0)))
    s3d.hole(part, 6, on=s3d.Frame((-33.58, -depth / 2, 1.57), normal=(0, -1, 0)))
    well = s3d.poly([(-44, floor + 10), (-15, floor + 10), (-39, -height / 2 - 1), (-68, -height / 2 - 1)])
    tool = s3d.at(s3d.extrude("magazine_well", well, 12, both=True), rx=90)
    return s3d.cut(part, tool)


def trigger_guard(part, floor):
    guard = s3d.at(s3d.extrude("guard", s3d.rect(50, 29, r=9), 18, both=True), rx=90, x=9, z=floor - 14)
    inside = s3d.at(s3d.extrude("guard_void", s3d.rect(40, 23, r=8), 20, both=True), rx=90, x=7, z=floor - 13)
    guard = s3d.cut(guard, inside)
    return s3d.join(part, guard)
