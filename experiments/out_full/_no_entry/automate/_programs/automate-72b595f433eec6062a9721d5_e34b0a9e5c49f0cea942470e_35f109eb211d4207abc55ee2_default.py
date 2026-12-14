import sand3d as s3d


def cabinet_panel_layout():
    sheet_layout = sheet_layout_body()
    return s3d.assembly("cabinet_panel_layout", sheet_layout)


def sheet_layout_body():
    plywood_sheet = s3d.transform(block("plywood_sheet_piece", 1219.2, 2438.4, 11.91), x=-0.04, y=0.02, z=5.98)
    left_side = s3d.transform(left_grooved_side("left_grooved_side_piece"), x=-279.05, y=-761.98, z=17.89, ry=90)
    shelf_panel_1 = s3d.transform(block("shelf_panel_1", 903.29, 304.8, 11.91), x=-158, y=152.42, z=17.89)
    right_side = s3d.transform(right_grooved_side("right_grooved_side_piece"), x=-279.05, y=762.02, z=17.89, ry=-90)
    shelf_panel_2 = s3d.transform(block("shelf_panel_2", 903.29, 304.8, 11.91), x=-158, y=-457.18, z=17.89)
    shelf_panel_3 = s3d.transform(block("shelf_panel_3", 903.29, 304.8, 11.91), x=-158, y=-152.38, z=17.89)
    short_panel = s3d.transform(block("short_shelf_panel", 890.59, 304.8, 11.91), x=-164.35, y=457.22, z=17.89)
    long_panel = s3d.transform(block("long_shelf_panel", 914.4, 304.8, 11.91), x=-152.44, y=-1066.78, z=17.89)
    return s3d.group(
        "sheet_layout",
        plywood_sheet,
        left_side,
        shelf_panel_1,
        right_side,
        shelf_panel_2,
        shelf_panel_3,
        short_panel,
        long_panel,
    )


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def left_grooved_side(name, thickness=11.91, width=304.8, height=661.19):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    groove_width = height / 55.5
    groove_depth = thickness * 5.55 / 11.91
    tools = side_grooves(thickness, width, height, groove_width, groove_depth)
    s3d.cut(plate, tools)
    return plate


def side_grooves(thickness, width, height, groove_width, groove_depth):
    tool = s3d.box("groove", groove_depth, width, groove_width)
    first = s3d.at(s3d.copy(tool), x=-thickness / 2 + groove_depth / 2, z=-height / 4)
    middle = s3d.at(s3d.copy(tool), x=-thickness / 2 + groove_depth / 2)
    last = s3d.transform(s3d.copy(first), mirror="z")
    return [first, middle, last]


def right_grooved_side(name, thickness=11.91, width=304.8, height=661.19):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    groove = s3d.at(s3d.extrude("groove", s3d.rect(thickness / 2, width), thickness / 1), x=-thickness / 4)
    cuts = (s3d.at(s3d.copy(groove), z=-159.345), s3d.at(s3d.copy(groove), z=0), s3d.at(s3d.copy(groove), z=159.345))
    return s3d.cut(plate, cuts)
