import sand3d as s3d


def folding_table():
    boden = boden_body()
    extension_leaf = leaf(boden, "extension_leaf", y=15.77, z=385.89, ry=-90)
    end_flap = flap(extension_leaf, "end_flap", x=85.79, y=637.25, rz=82.32)
    return s3d.assembly("folding_table", boden, extension_leaf, end_flap)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(extension_leaf_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def flap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(end_flap_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def boden_body():
    base_panel_1 = s3d.transform(block("base_panel_1", 1185, 1000, 15), y=-487.23, z=7.49)
    hinge_strip_1 = s3d.transform(block("hinge_strip_1", 1185, 18, 1), y=3.77, z=385.49)
    base_panel_2 = s3d.transform(block("base_panel_2", 1185, 1000, 15), y=-487.23, z=377.49)
    back_panel = s3d.transform(block("back_panel", 1185, 355, 15), y=5.27, z=192.49, rx=90)
    divider_panel_1 = s3d.transform(block("divider_panel_1", 355, 965, 15), x=-256.17, y=-484.73, z=192.49, ry=90)
    divider_panel_2 = s3d.transform(block("divider_panel_2", 355, 965, 15), x=164.02, y=-484.73, z=192.49, ry=90)
    support_rail_1 = s3d.transform(block("support_rail_1", 1155, 15, 20), y=-977.23, z=362.49, rx=90)
    hinge_rod_2 = s3d.transform(hinge_rod("hinge_rod_2"), y=14.27, z=385.94)
    side_panel_1 = s3d.transform(block("side_panel_1", 355, 985, 15), x=585, y=-494.73, z=192.49, ry=90)
    support_rail_2 = s3d.transform(block("support_rail_2", 1155, 15, 20), y=-977.23, z=22.49, rx=90)
    side_panel_2 = s3d.transform(block("side_panel_2", 355, 985, 15), x=-585, y=-494.73, z=192.49, ry=90)
    return s3d.group(
        "boden_body",
        base_panel_1,
        hinge_strip_1,
        base_panel_2,
        back_panel,
        divider_panel_1,
        divider_panel_2,
        support_rail_1,
        hinge_rod_2,
        side_panel_1,
        support_rail_2,
        side_panel_2,
    )


def extension_leaf_body(name):
    rod_piece = s3d.transform(hinge_rod(f"{name}_hinge_rod"), x=85.64, y=635.76, rz=-7.68, ry=90)
    strip_1 = s3d.transform(block(f"{name}_hinge_strip_1", 1185, 18, 1), x=83.79, y=625.41, rz=-7.68, ry=90)
    panel = s3d.transform(block(f"{name}_extension_panel", 1185, 640, 15), x=34.32, y=318.27, rz=-7.68, ry=90)
    strip_2 = s3d.transform(block(f"{name}_hinge_strip_2", 1185, 18, 1), x=0.71, y=8.99, rz=-7.68, ry=90)
    return s3d.group(name, rod_piece, strip_1, panel, strip_2)


def end_flap_body(name):
    flap_piece = s3d.transform(rounded_flap(f"{name}_rounded_flap"), x=153.88, y=88.87, rz=-62.73, ry=90)
    strip_piece = s3d.transform(block(f"{name}_hinge_strip", 1185, 18, 1), x=7.77, y=4.57, rz=-62.73, ry=90)
    return s3d.group(name, flap_piece, strip_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def hinge_rod(name, length=1185, diameter=3, rib_d=0.1):
    core = s3d.at(s3d.extrude(name + "_core", s3d.circle(diameter), length, both=True), ry=90)
    rib = s3d.at(s3d.extrude(name + "_rib", s3d.circle(rib_d), length, both=True), ry=90, y=diameter / 2)
    twin = s3d.transform(s3d.copy(rib), mirror="y")
    s3d.join(core, rib, twin)
    return s3d.at(core, z=diameter / 2)


def rounded_flap(name, w=1185, d=355, t=15):
    r = 100
    lower_h = d - r
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, lower_h), t, both=True), y=-r / 2)
    upper = s3d.at(s3d.extrude(name + "_upper", s3d.rect(w - 2 * r, r), t, both=True), y=d / 2 - r / 2)
    s3d.join(plate, upper)
    end = s3d.at(s3d.cylinder(name + "_end", 2 * r, t), y=d / 2 - r, z=-t / 2)
    other = s3d.transform(s3d.copy(end), mirror="x")
    s3d.join(plate, end, other)
    slot_w = 190
    slot_d = 12
    slots = s3d.at(
        s3d.extrude(name + "_slot", s3d.rect(slot_w, slot_d), t + 2, both=True),
        on=s3d.grid(2, 1, 800).move(y=d / 2 - 20),
    )
    s3d.cut(plate, slots)
    return plate
