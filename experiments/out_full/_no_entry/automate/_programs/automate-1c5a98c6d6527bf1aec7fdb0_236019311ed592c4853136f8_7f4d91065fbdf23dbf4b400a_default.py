import sand3d as s3d


def sliding_gate():
    part_a = part_a_body()
    pin_carriage = carriage(part_a, "pin_carriage", x=123.61, y=-420.65, z=1025.49, ry=90)
    return s3d.assembly("sliding_gate", part_a, pin_carriage, pin_carriage=pin_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carriage = s3d.at(pin_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pin_carriage, frame, kind="prismatic", range=(-213.5, 27.3))
    s3d.joint(f"{name}_spin", pin_carriage, frame, kind="continuous")
    return pin_carriage


def part_a_body():
    gate_panel_1 = s3d.transform(block("gate_panel_1", 914.4, 50.8, 203.2), x=88.69, y=0.04, z=304.76, rz=90)
    gate_panel_2 = s3d.transform(block("gate_panel_2", 914.4, 50.8, 203.2), x=88.69, y=0.04, z=507.96, rz=90)
    crossbar_1 = s3d.transform(block("crossbar_1", 914.4, 50.8, 101.6), x=88.69, y=0.04, z=852.65, rz=90)
    gate_panel_3 = s3d.transform(block("gate_panel_3", 914.4, 50.8, 203.2), x=88.69, y=0.04, z=711.16, rz=90)
    crossbar_2 = s3d.transform(block("crossbar_2", 914.4, 50.8, 101.6), x=88.69, y=0.04, z=954.95, rz=90)
    left_guide_rail_1 = s3d.transform(left_guide_rail("left_guide_rail_1"), x=145.84, y=425.49, z=609.56)
    right_guide_rail_1 = s3d.transform(right_guide_rail("right_guide_rail_1"), x=145.84, y=-425.41, z=609.56, rz=90)
    right_guide_rail_2 = s3d.transform(right_guide_rail("right_guide_rail_2"), x=31.54, y=425.49, z=609.56, rz=-90)
    left_guide_rail_2 = s3d.transform(left_guide_rail("left_guide_rail_2"), x=31.54, y=-425.41, z=609.56, rz=180)
    locking_pin_2 = s3d.transform(locking_pin("locking_pin_2"), x=-120.37, y=281.68, z=889.33, rz=90)
    gate_panel_4 = s3d.transform(block("gate_panel_4", 914.4, 50.8, 203.2), x=88.69, y=0.04, z=101.56, rz=90)
    return s3d.group(
        "part_a_body",
        gate_panel_1,
        gate_panel_2,
        crossbar_1,
        gate_panel_3,
        crossbar_2,
        left_guide_rail_1,
        right_guide_rail_1,
        right_guide_rail_2,
        left_guide_rail_2,
        locking_pin_2,
        gate_panel_4,
    )


def pin_carriage_body(name):
    piece = s3d.transform(locking_pin(f"{name}_piece"), z=-30.51, rx=90)
    return s3d.group(name, piece)


def locking_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 114.3, both=True), rx=90)


def left_guide_rail(name, width=63.5, height=63.5, length=1219.2):
    wall = width * 0.15
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-width / 2 + wall, -height / 2),
            (-width / 2 + wall, height / 2 - wall),
            (width / 2, height / 2 - wall),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    return s3d.extrude(name, profile, length, both=True)


def right_guide_rail(name, w=63.5, d=63.5, length=1219.2):
    thickness = 9.525
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + thickness, -d / 2),
            (-w / 2 + thickness, d / 2 - thickness),
            (w / 2, d / 2 - thickness),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    for_x = s3d.grid(1, 4, 0, length / 5, on=s3d.Frame((-w / 2 + thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    for_y = s3d.grid(1, 4, 0, length / 5, on=s3d.Frame((0, d / 2 - thickness / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(rail, 6, on=for_x)
    s3d.hole(rail, 6, on=for_y)
    return rail


def block(name, sx=914.4, sy=50.8, sz=203.2):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
