import sand3d as s3d


def part_a_assembly():
    part_a = part_a_body()
    sliding_carriage = carriage(part_a, "sliding_carriage", x=-726.81, y=-820.91, z=54.8, ry=-90)
    upper_left_roller = spinning_roller(
        sliding_carriage, "upper_left_roller", x=-10.37, y=45.1, z=-101.6, rx=90, ry=-67.48, rz=-90
    )
    lower_left_roller = spinning_roller(
        sliding_carriage, "lower_left_roller", x=15.03, y=45.1, z=-50.8, rx=-90, ry=-67.48, rz=-90
    )
    upper_center_roller = spinning_roller(sliding_carriage, "upper_center_roller", x=-10.21, y=-14.97, z=-127, rx=90)
    lower_center_roller = spinning_roller(sliding_carriage, "lower_center_roller", x=-38.55, y=-14.97, z=-76.2, rx=90)
    upper_right_roller = spinning_roller(sliding_carriage, "upper_right_roller", x=-10.21, y=10.43, z=-25.4, rx=-90)
    return s3d.assembly(
        "part_a_assembly",
        part_a,
        sliding_carriage,
        upper_left_roller,
        lower_left_roller,
        upper_center_roller,
        lower_center_roller,
        upper_right_roller,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-1336.7, 35.6))
    return body


def spinning_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(roller_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_a_body():
    rail_1 = s3d.transform(frame_rail("frame_rail_1"), x=-724.27, y=3.81, z=65.18)
    rail_2 = s3d.transform(frame_rail("frame_rail_2"), x=724.17, y=4.07, z=65.43, ry=-90)
    rail_3 = s3d.transform(frame_rail("frame_rail_3"), x=0.27, y=-796.29, z=65.18, rz=-90)
    rail_4 = s3d.transform(frame_rail("frame_rail_4"), x=0.27, y=804.17, z=65.18, rz=90)
    return s3d.group("part_a", rail_1, rail_2, rail_3, rail_4)


def sliding_carriage_body(name):
    piece = s3d.transform(corner_bracket(f"{name}_piece"), x=-16.72, y=16.78, z=-76.2, ry=-90)
    return s3d.group(name, piece)


def roller_body(name):
    piece = s3d.transform(roller(f"{name}_piece"), z=-12.7)
    return s3d.group(name, piece)


def frame_rail(name, length=1524, width=76.2, thickness=6.35):
    half = width / 2
    inner = half - thickness
    profile = s3d.poly(
        [(-half, -half), (half, -half), (half, -inner), (-inner, -inner), (-inner, half), (-half, half)], fillet=1
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, rx=90)


def roller(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 25.4, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob)


def corner_bracket(
    name,
    length=152.4,
    width=76.2,
    height=76.2,
    thickness=6.35,
    pin_d=8,
    pin_length=25.4,
    upper_pin_z=21.83,
    lower_pin_z=-6.52,
    foot_pin_y=28.32,
):
    upright = s3d.at(s3d.extrude(name, s3d.rect(length, thickness), height, both=True), y=(-width + thickness) / 2)
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(length, width - thickness), thickness, both=True),
        y=thickness / 2,
        z=(-height + thickness) / 2,
    )
    bracket = s3d.join(upright, foot)
    bracket = horizontal_pins(
        bracket, pin_d, pin_length, length / 3, -width / 2 + thickness + pin_length / 2, lower_pin_z, upper_pin_z
    )
    bracket = foot_pins(bracket, pin_d, pin_length, length / 3, foot_pin_y, -height / 2 + thickness)
    return bracket


def horizontal_pins(bracket, diameter, reach, pitch, y, low, high):
    pin = s3d.at(s3d.extrude("side_pin", s3d.circle(diameter), reach, both=True), rx=90)
    pair = s3d.at(pin, on=s3d.grid(2, 1, 2 * pitch), y=y, z=low)
    middle = s3d.at(s3d.extrude("upper_pin", s3d.circle(diameter), reach, both=True), rx=90, y=y, z=high)
    return s3d.join(bracket, pair, middle)


def foot_pins(bracket, diameter, reach, pitch, y, z):
    pin = s3d.extrude("foot_pin", s3d.circle(diameter), reach)
    pins = s3d.at(pin, on=s3d.grid(2, 1, pitch), y=y, z=z)
    return s3d.join(bracket, pins)
