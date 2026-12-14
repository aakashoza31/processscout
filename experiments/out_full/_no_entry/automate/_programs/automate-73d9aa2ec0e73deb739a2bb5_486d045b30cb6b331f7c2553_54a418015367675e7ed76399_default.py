import sand3d as s3d


def wardrobe_storage_unit():
    part_e = part_e_body()
    rod = clothes_rail(part_e, "rod", x=-1706.04, y=0.02, z=2200.01, ry=90)
    return s3d.assembly("wardrobe_storage_unit", part_e, rod)


def clothes_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod = s3d.at(rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", rod, frame, kind="continuous")
    return rod


def part_e_body():
    short_shelf_1 = s3d.transform(block("short_shelf_1", 350, 910, 24), x=247.96, y=-114.98, z=212.01, rz=90)
    narrow_end_panel = s3d.transform(block("narrow_end_panel", 24, 350, 3050), x=1707.96, y=-114.98, z=1525.01)
    wide_shelf_1 = s3d.transform(block("wide_shelf_1", 1489, 580, 24), x=-961.54, y=-6.75, z=188.32, rx=15)
    short_shelf_2 = s3d.transform(block("short_shelf_2", 350, 910, 24), x=247.96, y=-114.98, z=612.01, rz=90)
    grooved_upright_piece = s3d.transform(grooved_upright("grooved_upright"), x=707.96, y=-114.98, z=1525.01)
    left_side_panel_piece = s3d.transform(left_side_panel("left_side_panel"), x=-1708.04, y=0.02, z=1525.01, rz=180)
    short_shelf_3 = s3d.transform(block("short_shelf_3", 350, 910, 24), x=247.96, y=-114.98, z=412.01, rz=90)
    right_side_panel_piece = s3d.transform(right_side_panel("right_side_panel"), x=-212.04, y=0.02, z=1525.01, rz=180)
    wide_shelf_2 = s3d.transform(block("wide_shelf_2", 1489, 580, 24), x=-961.54, y=-6.75, z=463.17, rx=15)
    short_shelf_4 = s3d.transform(block("short_shelf_4", 350, 910, 24), x=247.96, y=-114.98, z=812.01, rz=90)
    return s3d.group(
        "part_e_body",
        short_shelf_1,
        narrow_end_panel,
        wide_shelf_1,
        short_shelf_2,
        grooved_upright_piece,
        left_side_panel_piece,
        short_shelf_3,
        right_side_panel_piece,
        wide_shelf_2,
        short_shelf_4,
    )


def rod_body(name):
    piece = s3d.transform(hanging_rod(f"{name}_piece"), x=0, y=0, z=746, rx=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def grooved_upright(name, width=24, depth=350, height=3050):
    plate = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    band_h = height / 100
    tool = s3d.extrude("groove", s3d.rect(width / 2, depth), band_h, both=True)
    for_tool_1 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.34)
    for_tool_2 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.28)
    for_tool_3 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.22)
    for_tool_4 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.16)
    s3d.cut(plate, for_tool_1, for_tool_2, for_tool_3, for_tool_4)
    return plate


def left_side_panel(name, width=24, depth=580, height=3050):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return panel


def hanging_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(50.0), 1492.0, both=True), rx=90)


def right_side_panel(name, width=24, depth=580, height=3050):
    panel = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return panel
