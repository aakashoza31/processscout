import sand3d as s3d


def closet():
    closet_structure = closet_structure_body()
    moving_storage = pullout_storage(closet_structure, "moving_storage", x=-476.25, y=-457.2, z=31.75, rx=90)
    return s3d.assembly("closet", closet_structure, moving_storage, moving_storage=moving_storage)


def pullout_storage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_storage = s3d.at(moving_storage_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_storage, frame, kind="prismatic", range=(-108, 209.5))
    return moving_storage


def closet_structure_body():
    upper_cabinet = s3d.transform(
        block("upper_cabinet_piece", 1498.6, 304.8, 806.45), x=0, y=508, z=1800.23, rx=0, ry=0, rz=0
    )
    support_rail_1 = s3d.transform(
        block("support_rail_1_piece", 482.6, 101.6, 12.7), x=-476.25, y=596.9, z=6.35, rx=0, ry=0, rz=0
    )
    support_rail_2 = s3d.transform(
        block("support_rail_2_piece", 482.6, 101.6, 12.7), x=-476.25, y=101.6, z=6.35, rx=0, ry=0, rz=0
    )
    dresser_unit = s3d.transform(
        block("dresser_unit_piece", 520.7, 825.5, 1003.3), x=488.95, y=-222.25, z=501.65, rx=0, ry=0, rz=0
    )
    closet_enclosure_piece = s3d.transform(
        closet_enclosure("closet_enclosure_piece"), x=0, y=0, z=1206.5, rx=0, ry=0, rz=0
    )
    support_rail_3 = s3d.transform(
        block("support_rail_3_piece", 482.6, 101.6, 12.7), x=-476.25, y=101.6, z=831.85, rx=0, ry=0, rz=0
    )
    support_rail_4 = s3d.transform(
        block("support_rail_4_piece", 482.6, 101.6, 12.7), x=-476.25, y=603.25, z=831.85, rx=0, ry=0, rz=0
    )
    support_rail_5 = s3d.transform(
        block("support_rail_5_piece", 482.6, 101.6, 12.7), x=-476.25, y=-406.4, z=831.85, rx=0, ry=0, rz=0
    )
    support_rail_6 = s3d.transform(
        block("support_rail_6_piece", 482.6, 101.6, 12.7), x=-476.25, y=-406.4, z=6.35, rx=0, ry=0, rz=0
    )
    wire_shelving = s3d.transform(
        block("wire_shelving_piece", 914.4, 381, 1384.3), x=266.7, y=441.33, z=692.15, rx=0, ry=0, rz=0
    )
    left_side_panel_piece = s3d.transform(
        left_side_panel("left_side_panel_piece"), x=-234.95, y=101.6, z=419.1, rx=0, ry=0, rz=180
    )
    right_side_panel_piece = s3d.transform(
        right_side_panel("right_side_panel_piece"), x=-717.55, y=101.6, z=419.1, rx=0, ry=0, rz=180
    )
    back_panel = s3d.transform(
        block("back_panel_piece", 482.6, 6.35, 838.2), x=-476.25, y=657.22, z=419.1, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "closet_structure",
        upper_cabinet,
        support_rail_1,
        support_rail_2,
        dresser_unit,
        closet_enclosure_piece,
        support_rail_3,
        support_rail_4,
        support_rail_5,
        support_rail_6,
        wire_shelving,
        left_side_panel_piece,
        right_side_panel_piece,
        back_panel,
    )


def moving_storage_body(name):
    moving_storage_sliding_shelf = s3d.transform(
        block(f"{name}_sliding_shelf", 444.5, 1016, 12.7), x=0, y=0, z=-508, rx=90, ry=0, rz=0
    )
    moving_storage_storage_cabinet = s3d.transform(
        block(f"{name}_storage_cabinet", 431.8, 1016, 660.4), x=0, y=336.55, z=-508, rx=90, ry=0, rz=0
    )
    return s3d.group(name, moving_storage_sliding_shelf, moving_storage_storage_cabinet)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def closet_enclosure(name, w=1511.3, d=1333.5, h=2413, t=6.35, door_w=889, door_h=1981.2):
    enclosure = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    enclosure = s3d.shell(enclosure, t, open="top bottom")
    return doorway(enclosure, w, d, h, t, door_w, door_h)


def doorway(ob, w, d, h, t, width, height):
    tool = s3d.extrude("doorway", s3d.rect(width, t * 2), height)
    tool = s3d.at(tool, x=-w / 2 + t + width / 2, y=-d / 2 + t / 2, z=-h / 2 + t)
    return s3d.cut(ob, tool)


def left_side_panel(name, thickness=12.7, width=1117.6, height=838.2):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    return panel


def right_side_panel(name, width=12.7, length=1117.6, height=838.2):
    panel = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    return panel
