import sand3d as s3d


def cabinet():
    cabinet_structure = cabinet_structure_body()
    folding_support = shelf_support(cabinet_structure, "folding_support", y=-30.2, z=16.75, ry=90)
    return s3d.assembly("cabinet", cabinet_structure, folding_support)


def shelf_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_support = s3d.at(folding_support_body(name), on=frame)
    s3d.joint(f"{name}_spin", folding_support, frame, kind="continuous")
    return folding_support


def cabinet_structure_body():
    back_panel_piece = s3d.transform(
        block("back_panel_piece", 266.7, 165.1, 19.05), x=0, y=-141.32, z=118.35, rx=90, ry=0, rz=0
    )
    shelf_1_piece = s3d.transform(shelf("shelf_1_piece"), x=0, y=-93.7, z=26.27, rx=0, ry=0, rz=0)
    side_panel_1_piece = s3d.transform(
        side_panel("side_panel_1_piece"), x=-142.88, y=-93.7, z=118.35, rx=0, ry=90, rz=0
    )
    side_panel_2_piece = s3d.transform(side_panel("side_panel_2_piece"), x=142.88, y=-93.7, z=118.35, rx=0, ry=90, rz=0)
    shelf_2_piece = s3d.transform(shelf("shelf_2_piece"), x=0, y=-93.7, z=210.43, rx=0, ry=0, rz=0)
    return s3d.group(
        "cabinet_structure", back_panel_piece, shelf_1_piece, side_panel_1_piece, side_panel_2_piece, shelf_2_piece
    )


def folding_support_body(name):
    support_bar_piece = s3d.transform(
        block(f"{name}_support_bar", 3.18, 203.2, 19.05), x=-40.31, y=93.75, z=0, rx=0, ry=90, rz=28.62
    )
    support_arm_1_piece = s3d.transform(
        block(f"{name}_support_arm_1", 150.81, 203.2, 19.05), x=-40.31, y=93.75, z=76.99, rx=0, ry=90, rz=28.62
    )
    support_arm_2_piece = s3d.transform(
        block(f"{name}_support_arm_2", 150.81, 203.2, 19.05), x=-40.31, y=93.75, z=-76.99, rx=0, ry=90, rz=28.62
    )
    return s3d.group(name, support_bar_piece, support_arm_1_piece, support_arm_2_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def shelf(name, width=304.8, depth=127, thickness=19.05):
    base = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    recess = s3d.extrude(
        "edge_recess",
        s3d.rect(width * 0.75 + thickness / 3, thickness * 2 / 3, r=thickness / 3),
        thickness * 2,
        both=True,
    )
    recess = s3d.at(recess, y=-depth / 2 + thickness / 3)
    s3d.cut(base, recess)
    return base


def side_panel(name, width=203.2, depth=127, thickness=19.05, bore_d=12.7, recess=6.35):
    panel = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    edge_bores(panel, bore_d, width, depth)
    edge_recess(panel, width, depth, thickness, recess)
    return panel


def edge_bores(panel, diameter, width, depth):
    frames = s3d.grid(2, 1, width * 0.625).move(y=-depth / 2)
    s3d.hole(panel, diameter, on=frames)
    return panel


def edge_recess(panel, width, depth, thickness, recess):
    tool = s3d.extrude("edge_recess", s3d.rect(width * 0.625, recess), thickness, both=True)
    tool = s3d.at(tool, y=-depth / 2 + recess / 2)
    s3d.cut(panel, tool)
    return panel
