import sand3d as s3d


def shelving_unit():
    upper_shelf = upper_shelf_body()
    part_b_body = spinning_body(upper_shelf, "part_b_body", y=-3, z=43, ry=90)
    lower_shelf = shelf(part_b_body, "lower_shelf", x=-32, rz=90)
    return s3d.assembly("shelving_unit", upper_shelf, part_b_body, lower_shelf)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_rack_body = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_spin", shelf_rack_body, frame, kind="continuous")
    return shelf_rack_body


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_panel_body = s3d.at(lower_shelf_body(name), on=frame)
    s3d.joint(f"{name}_spin", shelf_panel_body, frame, kind="continuous")
    return shelf_panel_body


def upper_shelf_body():
    shelf_panel_1 = s3d.transform(shelf_panel("shelf_panel_1"), x=0, y=-18, z=44, rx=0, ry=0, rz=0)
    return s3d.group("upper_shelf", shelf_panel_1)


def part_b_body(name):
    part_b_body_piece = s3d.transform(shelf_rack(f"{name}_piece"), x=3, y=18, z=0, rx=0, ry=-90, rz=0)
    return s3d.group(name, part_b_body_piece)


def lower_shelf_body(name):
    lower_shelf_piece = s3d.transform(shelf_panel(f"{name}_piece"), x=-1, y=-15, z=0, rx=0, ry=90, rz=0)
    return s3d.group(name, lower_shelf_piece)


def shelf_panel(name):
    return s3d.extrude(name, s3d.rect(96.0, 30.0), 2.0, both=True)


def shelf_rack(name, w=96, d=36, h=80, post=8, board=2, bearer=4, pitch=30, bottom=13, lip=3):
    end = s3d.at(end_frame(name, d, h, post), x=w / 2 - post / 2)
    rack = s3d.join(end, s3d.transform(s3d.copy(end), mirror="x"))
    shelves = lower_shelves(w - 2 * post, d, board, bearer, pitch, -h / 2 + bottom)
    top = shelf_board("top", w - 2 * post, d, board, lip, h / 2 - lip - board)
    back = s3d.at(s3d.box("back_lip", w - 2 * post, d / 6, lip), y=d / 2 - d / 12, z=h / 2 - lip)
    return s3d.join(rack, shelves, top, back)


def end_frame(name, depth, height, width):
    leg = s3d.at(s3d.box(name, width, depth / 6, height), y=depth / 2 - depth / 12, z=-height / 2)
    opposite = s3d.transform(s3d.copy(leg), mirror="y")
    cross = s3d.at(s3d.box("cap", width, depth, width), z=height / 2 - width)
    return s3d.join(leg, opposite, cross)


def shelf_board(name, span, depth, thickness, support, z):
    plank = s3d.at(s3d.extrude(name, s3d.rect(span, depth), thickness), z=z)
    rail = s3d.at(s3d.box("bearer", support, depth, support), x=span / 2 - support / 2, z=z - support)
    return s3d.join(plank, rail, s3d.transform(s3d.copy(rail), mirror="x"))


def lower_shelves(span, depth, thickness, support, pitch, z):
    shelf = shelf_board("shelf", span, depth, thickness, support, 0)
    frames = s3d.grid(2, px=pitch, on=s3d.Frame((0, 0, z + pitch / 2), normal=(0, 1, 0), up=(1, 0, 0)))
    return s3d.at(shelf, on=frames, rx=90, rz=90)
