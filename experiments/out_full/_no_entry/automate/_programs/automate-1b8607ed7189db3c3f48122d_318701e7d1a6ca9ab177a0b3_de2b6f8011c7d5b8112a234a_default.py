import sand3d as s3d


def storage_cabinet():
    cabinet_structure = cabinet_structure_body()
    lower_shelf_carriage = shelf(cabinet_structure, "lower_shelf_carriage", x=-685, y=640.05, z=1787.34)
    upper_shelf_carriage = shelf(
        cabinet_structure, "upper_shelf_carriage", x=-685, y=640.05, z=2226.6, range=(-2203.6, 323.4)
    )
    middle_shelf_carriage = shelf(
        cabinet_structure, "middle_shelf_carriage", x=-685, y=640.05, z=1029.84, range=(-1006.8, 1520.2)
    )
    extension_shelf_carriage = shelf(middle_shelf_carriage, "extension_shelf_carriage", z=387.98, range=(-388, 0))
    return s3d.assembly(
        "storage_cabinet",
        cabinet_structure,
        lower_shelf_carriage,
        upper_shelf_carriage,
        middle_shelf_carriage,
        extension_shelf_carriage,
    )


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-1764.3, 762.7)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_body = s3d.at(shelf_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", shelf_body, frame, kind="prismatic", range=range)
    return shelf_body


def cabinet_structure_body():
    side_panel_piece = side_panel("cabinet_structure_side_panel")
    side_panel_piece = s3d.transform(side_panel_piece, x=-610, y=30.05, z=470.02)
    cabinet_shell_piece = cabinet_shell("cabinet_structure_cabinet_shell")
    cabinet_shell_piece = s3d.transform(cabinet_shell_piece, x=0, y=0.05, z=1275.02)
    shelf_unit_piece = shelf_unit("cabinet_structure_shelf_unit")
    shelf_unit_piece = s3d.transform(shelf_unit_piece, x=480, y=166.55, z=985.02, rz=-90)
    return s3d.group("cabinet_structure", side_panel_piece, cabinet_shell_piece, shelf_unit_piece)


def shelf_carriage_body(name):
    piece = shelf_board(f"{name}_piece")
    piece = s3d.transform(piece, x=150, y=-760, z=-11.5, rz=90)
    return s3d.group(name, piece)


def side_panel(name):
    return block(name, 150, 1220, 940)


def shelf_board(name):
    return block(name, 1520, 300, 23)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def cabinet_shell(
    name,
    w=1970,
    d=2360,
    h=2550,
    wall=300,
    step_width=830,
    step_depth=240,
    door_width=700,
    door_height=2000,
    door_offset=15,
):
    outer = stepped_plan(w, d, step_width, step_depth)
    body = s3d.extrude(name, outer, h, both=True)
    inner = stepped_plan(w - 2 * wall, d - 2 * wall, step_width, step_depth)
    body = s3d.pocket(body, inner, depth=h, on=s3d.Frame((0, 0, h / 2)))
    return doorway(body, door_width, door_height, wall, door_offset, d, h)


def stepped_plan(w, d, step_width, step_depth):
    return s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2 + step_width, d / 2),
            (-w / 2 + step_width, d / 2 - step_depth),
            (-w / 2, d / 2 - step_depth),
        ]
    )


def doorway(body, width, height, depth, offset, d, h):
    frame = s3d.Frame((offset, -d / 2, (height - h) / 2), normal=(0, -1, 0), up=(0, 0, 1))
    return s3d.pocket(body, s3d.rect(width, height), depth=depth, on=frame)


def shelf_unit(name, width=1427, depth=410, height=1970, letter_size=290, line_pitch=380, text_left=-536):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    first = height / 2 - 250
    panel = s3d.cut(
        panel,
        lettering("H=197", letter_size, text_left, first, depth),
        lettering("B=142,7", letter_size, text_left, first - line_pitch, depth),
        lettering("(135)", letter_size, text_left - 18, first - 2 * line_pitch, depth),
        lettering("T=41", letter_size, text_left - 23, first - 3 * line_pitch, depth),
    )
    return clear_counters(panel, text_left + 60, first - line_pitch, depth, letter_size)


def lettering(words, size, left, z, depth):
    tool = s3d.extrude("lettering", s3d.text(words, size), depth, both=True)
    return s3d.at(tool, rx=90, x=left, z=z, anchor="-X")


def clear_counters(panel, x, z, depth, size):
    tool = s3d.extrude("counter", s3d.rect(size * 7 / 29, size * 15 / 29), depth, both=True)
    return s3d.cut(panel, s3d.at(tool, rx=90, x=x, z=z))
