import sand3d as s3d


def folding_table():
    part_b = part_b_body()
    part_e_body = spinning_body(part_b, "part_e_body", x=-601, z=143, rx=90)
    part_g_body = spinning_body_(part_b, "part_g_body", x=-36, y=-20, z=207, rx=90)
    return s3d.assembly("folding_table", part_b, part_e_body, part_g_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_e_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_g_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_b_body():
    support_batten_1 = s3d.transform(block("support_batten_1", 100, 1060, 18), x=-86, z=177)
    tabletop_panel = s3d.transform(block("tabletop_panel", 560, 1380, 18), x=-316, z=195)
    single_knuckle_hinge_leaf_1 = s3d.transform(
        single_knuckle_hinge_leaf("single_knuckle_hinge_leaf_1"), x=-580, z=143, rx=180, rz=180
    )
    double_knuckle_hinge_leaf_1 = s3d.transform(double_knuckle_hinge_leaf("double_knuckle_hinge_leaf_1"), x=-57, z=207)
    support_rail_1 = s3d.transform(block("support_rail_1", 40, 1060, 40), x=-576, z=166)
    return s3d.group(
        "part_b_body",
        support_batten_1,
        tabletop_panel,
        single_knuckle_hinge_leaf_1,
        double_knuckle_hinge_leaf_1,
        support_rail_1,
    )


def part_e_body(name):
    folding_leg = s3d.transform(block(f"{name}_folding_leg", 40, 1100, 140), x=25, y=-73, rx=90)
    double_knuckle = s3d.transform(double_knuckle_hinge_leaf(f"{name}_double_knuckle_hinge_leaf"), x=21, rx=90, rz=180)
    return s3d.group(name, folding_leg, double_knuckle)


def part_g_body(name):
    tabletop_leaf = s3d.transform(block(f"{name}_folding_tabletop_leaf", 640, 1380, 18), x=320, y=-10, z=-20, rx=90)
    batten = s3d.transform(block(f"{name}_support_batten", 100, 1060, 18), x=50, y=-28, z=-20, rx=90)
    single_leaf = s3d.transform(
        single_knuckle_hinge_leaf(f"{name}_single_knuckle_hinge_leaf"), x=21, z=-20, rx=90, rz=180
    )
    rail = s3d.transform(block(f"{name}_support_rail", 40, 1060, 40), x=620, y=-39, z=-20, rx=90)
    return s3d.group(name, tabletop_leaf, batten, single_leaf, rail)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def single_knuckle_hinge_leaf(name, w=48, length=100, thickness=2, barrel_d=6, barrel_l=40, edge=13.17):
    axis_x = (w - barrel_d) / 2
    profile = s3d.poly(
        [
            (-w / 2, -length / 2),
            (edge, -length / 2),
            (edge, -barrel_l / 2),
            (axis_x, -barrel_l / 2),
            (axis_x, barrel_l / 2),
            (edge, barrel_l / 2),
            (edge, length / 2),
            (-w / 2, length / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, thickness, both=True), z=-(barrel_d - thickness) / 2)
    barrel = s3d.transform(s3d.extrude(name + "_knuckle", s3d.circle(barrel_d), barrel_l, both=True), x=axis_x, rx=90)
    return s3d.join(plate, barrel)


def double_knuckle_hinge_leaf(
    name, width=48, length=100, thickness=2, barrel_d=6, barrel_length=32.5, barrel_pitch=67.5, leaf_edge=13.17
):
    radius = barrel_d / 2
    axis_x = width / 2 - radius
    plate_width = width / 2 + leaf_edge
    plate = s3d.extrude(name, s3d.rect(plate_width, length), thickness, both=True)
    plate = s3d.transform(plate, x=(leaf_edge - width / 2) / 2, z=-radius + thickness / 2)
    tab_width = axis_x - leaf_edge
    tab = s3d.extrude("tab", s3d.rect(tab_width, barrel_length), thickness, both=True)
    tab = s3d.transform(tab, x=(axis_x + leaf_edge) / 2, y=-barrel_pitch / 2, z=-radius + thickness / 2)
    barrel = s3d.extrude("hinge_barrel", s3d.circle(barrel_d), barrel_length, both=True)
    barrel = s3d.transform(barrel, x=axis_x, rx=90, y=-barrel_pitch / 2)
    half = s3d.join(tab, barrel)
    other_half = s3d.transform(s3d.copy(half), mirror="y")
    return s3d.join(plate, half, other_half)
