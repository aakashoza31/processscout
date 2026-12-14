import sand3d as s3d


def storage_box():
    box_shell = box_shell_body()
    left_carriage = lift_carriage(box_shell, "left_carriage", x=-6.25, y=-48.65, z=4.99, rx=90)
    hinge_arm = hinge_link(box_shell, "hinge_arm", x=10, y=-28.71, z=44.38, rx=90, ry=-34.9, rz=90)
    right_carriage = guide_carriage(box_shell, "right_carriage", x=-60, y=-50.98, z=4.99, rx=90)
    lid_assembly = lid(box_shell, "lid_assembly", x=15, y=-28.71, z=49.99, rz=-177.48)
    return s3d.assembly("storage_box", box_shell, left_carriage, hinge_arm, right_carriage, lid_assembly)


def lift_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(left_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-29.9, 0))
    return carriage


def hinge_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    arm = s3d.at(hinge_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", arm, frame, kind="continuous")
    return arm


def guide_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(right_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-32.3, 0))
    return carriage


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(lid_assembly_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover, frame, kind="continuous")
    return cover


def box_shell_body():
    part_a_piece = s3d.transform(part_a("box_shell_part_a"), x=-25, y=-26.21, z=24.99)
    shelf_board_1 = s3d.transform(block("box_shell_shelf_board_1", 70, 40, 5), x=-25, y=-3.71, z=29.88)
    shelf_board_2 = s3d.transform(block("box_shell_shelf_board_2", 70, 40, 5), x=-25, y=-3.71, z=2.49)
    side_wall_1 = s3d.transform(block("box_shell_side_wall_1", 5, 40, 50), x=12.5, y=-3.71, z=24.99)
    side_wall_2 = s3d.transform(block("box_shell_side_wall_2", 5, 40, 50), x=-62.5, y=-3.71, z=24.99)
    back_panel_piece = s3d.transform(block("box_shell_back_panel", 80, 5, 50), x=-25, y=18.79, z=24.99)
    return s3d.group(
        "box_shell", part_a_piece, shelf_board_1, shelf_board_2, side_wall_1, side_wall_2, back_panel_piece
    )


def left_carriage_body(name):
    pivot_bushing_piece = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), x=0, y=11.2, z=1.25, rx=90)
    part_g_piece = s3d.transform(part_g(f"{name}_part_g"), x=0, y=11.2, z=-20, rx=90)
    support_plate_piece = s3d.transform(block(f"{name}_support_plate", 22.5, 30, 5), x=0, y=2.5, z=-20, rx=90)
    return s3d.group(name, pivot_bushing_piece, part_g_piece, support_plate_piece)


def hinge_arm_body(name):
    linkage_rail_piece = s3d.transform(block(f"{name}_linkage_rail", 70, 2.5, 12), x=1.25, y=-6, z=-35, ry=90, rz=90)
    pivot_bushing_piece = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), x=-1.25, y=-6, z=-35, rz=90)
    return s3d.group(name, linkage_rail_piece, pivot_bushing_piece)


def right_carriage_body(name):
    support_plate_piece = s3d.transform(block(f"{name}_support_plate", 22.5, 30, 5), x=16.25, y=2.5, z=-20, rx=90)
    part_g_piece = s3d.transform(part_g(f"{name}_part_g"), x=16.25, y=11.2, z=-20, rx=90)
    pivot_bushing_piece = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), x=16.25, y=11.2, z=1.25, rx=90)
    return s3d.group(name, support_plate_piece, part_g_piece, pivot_bushing_piece)


def lid_assembly_body(name):
    base_panel_piece = s3d.transform(block(f"{name}_base_panel", 40, 70, 2.5), x=-25, y=-40, z=-1.25)
    top_lid_piece = s3d.transform(top_lid(f"{name}_top_lid"), x=-25, y=-40, z=1.25)
    pivot_bushing_piece = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), x=-25, y=-40, z=3.75, rx=90)
    return s3d.group(name, base_panel_piece, top_lid_piece, pivot_bushing_piece)


def part_a(name, w=80, t=5, h=50):
    outer = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    outer = s3d.at(outer, rx=90)
    upper = rectangular_opening("upper_opening", w - 10, 12, t + 2)
    upper = s3d.at(upper, rx=90, z=13.39)
    lower_left = rectangular_opening("lower_left_opening", 32.5, 22.39, t + 2)
    lower_left = s3d.at(lower_left, rx=90, x=-18.75, z=-8.805)
    lower_right = s3d.copy(lower_left)
    lower_right = s3d.transform(lower_right, x=37.5)
    return s3d.cut(outer, upper, lower_left, lower_right)


def rectangular_opening(name, w, h, depth):
    return s3d.extrude(name, s3d.rect(w, h), depth, both=True)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def pivot_bushing(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.7), 2.5, both=True), rx=90)


def part_g(name, w=32.5, d=40, h=22.39):
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 10, d - 10), h + 2, both=True)
    return s3d.cut(outer, opening)


def top_lid(name, w=50, d=80, t=2.5):
    lid = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.chamfer(lid, 1.1, edges="all")
    return lid
