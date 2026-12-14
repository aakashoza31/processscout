import sand3d as s3d


def part_a_assembly():
    fixed_panel = fixed_panel_body()
    part_b_body = spinning_body(fixed_panel, "part_b_body", x=-265.04, y=-12.07, z=246.28, rx=165)
    inner_panel = panel(part_b_body, "inner_panel", x=535)
    upper_panel = folding_screen(part_b_body, "upper_panel", x=267.5, z=-195, rx=90, ry=-60, rz=-90)
    lower_panel = folding_screen(
        part_b_body, "lower_panel", x=535, z=195, ry=-90, piece_rz=-60, piece_x=-49.08, piece_y=90.02, piece_z=272.5
    )
    return s3d.assembly("part_a_assembly", fixed_panel, part_b_body, inner_panel, upper_panel, lower_panel)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(
        part_b_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_panel = s3d.at(inner_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", inner_panel, frame, kind="continuous")
    return inner_panel


def folding_screen(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-2.5, piece_y=102.5, piece_z=0, piece_rz=90):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_panel = s3d.at(panel_body(f"{name}", x=piece_x, y=piece_y, z=piece_z, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", upper_panel, frame, kind="continuous")
    return upper_panel


def fixed_panel_body():
    short_panel_1 = s3d.transform(
        block("short_panel_1", 400, 5, 205), x=-215.96, y=-99.02, z=269.58, rx=30, ry=-75, rz=90
    )
    return s3d.group("fixed_panel", short_panel_1)


def part_b_body_fn(name):
    part_b_body_piece = s3d.transform(part_b(f"{name}_piece"), x=267.5, y=-102.5)
    return s3d.group(name, part_b_body_piece)


def inner_panel_body(name):
    inner_panel_piece = s3d.transform(block(f"{name}_piece", 400, 5, 205), x=-49.08, y=90.02, ry=90, rz=-60)
    return s3d.group(name, inner_panel_piece)


def panel_body(name, x=-2.5, y=102.5, z=0, rz=90):
    panel_piece = s3d.transform(block(f"{name}_piece", 545, 5, 205), x=x, y=y, z=z, ry=90, rz=rz)
    return s3d.group(name, panel_piece)


def part_b_body_fn(name):
    part_b_body_piece = s3d.transform(part_b(f"{name}_piece"), x=267.5, y=-102.5)
    return s3d.group(name, part_b_body_piece)


def part_b(name, w=545, depth=205, h=400, wall=5):
    outer = s3d.extrude(name, s3d.rect(w, h), depth, both=True)
    outer = s3d.at(outer, rx=90)
    inner = s3d.extrude("inner", s3d.rect(w - 2 * wall, h - 2 * wall), depth + 2, both=True)
    inner = s3d.at(inner, rx=90)
    return s3d.cut(outer, inner)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
