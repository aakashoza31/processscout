import sand3d as s3d


def shelving_unit():
    part_b = part_b_body()
    adjustable_shelf = shelf(part_b, "adjustable_shelf", x=4.13, y=-264.05, z=869.95, rx=90, ry=-20.1, rz=90)
    return s3d.assembly("shelving_unit", part_b, adjustable_shelf)


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_shelf = s3d.at(adjustable_shelf_body(name), on=frame)
    s3d.joint(f"{name}_slide", adjustable_shelf, frame, kind="prismatic", range=(-48.6, 40.3))
    s3d.joint(f"{name}_spin", adjustable_shelf, frame, kind="continuous")
    return adjustable_shelf


def part_b_body():
    support_rail_1 = s3d.transform(block("support_rail_1", 44.45, 44.45, 520.7), x=282.57, y=-3.7, z=1958.97, rx=90)
    support_rail_2 = s3d.transform(block("support_rail_2", 44.45, 44.45, 520.7), x=0, y=278.87, z=1038.22, ry=90)
    upright_post_1 = s3d.transform(block("upright_post_1", 44.45, 44.45, 1981.2), x=282.57, y=-286.27, z=990.6)
    support_rail_3 = s3d.transform(block("support_rail_3", 44.45, 44.45, 520.7), x=0, y=-286.27, z=892.18, ry=90)
    support_rail_4 = s3d.transform(block("support_rail_4", 44.45, 44.45, 520.7), x=0, y=278.87, z=1241.42, ry=90)
    upright_post_2 = s3d.transform(block("upright_post_2", 44.45, 44.45, 1981.2), x=282.57, y=278.87, z=990.6)
    support_rail_5 = s3d.transform(block("support_rail_5", 44.45, 44.45, 520.7), x=0, y=278.87, z=98.43, ry=90)
    support_rail_6 = s3d.transform(block("support_rail_6", 44.45, 44.45, 520.7), x=0, y=-286.27, z=98.43, ry=90)
    support_rail_7 = s3d.transform(block("support_rail_7", 44.45, 44.45, 520.7), x=282.57, y=-3.7, z=98.43, rx=90)
    upright_post_3 = s3d.transform(block("upright_post_3", 44.45, 44.45, 1981.2), x=-282.57, y=-286.27, z=990.6)
    support_rail_8 = s3d.transform(block("support_rail_8", 44.45, 44.45, 520.7), x=0, y=-286.28, z=1241.42, ry=90)
    upright_post_4 = s3d.transform(block("upright_post_4", 44.45, 44.45, 1981.2), x=-282.58, y=278.87, z=990.6)
    support_rail_9 = s3d.transform(block("support_rail_9", 44.45, 44.45, 520.7), x=-282.58, y=-3.7, z=1958.98, rx=90)
    support_rail_10 = s3d.transform(block("support_rail_10", 44.45, 44.45, 520.7), x=-282.57, y=-3.7, z=98.43, rx=90)
    shelf_panel_2 = s3d.transform(block("shelf_panel_2", 520.7, 609.6, 6.35), x=0, y=-3.7, z=1266.82)
    return s3d.group(
        "part_b_body",
        support_rail_1,
        support_rail_2,
        upright_post_1,
        support_rail_3,
        support_rail_4,
        upright_post_2,
        support_rail_5,
        support_rail_6,
        support_rail_7,
        upright_post_3,
        support_rail_8,
        upright_post_4,
        support_rail_9,
        support_rail_10,
        shelf_panel_2,
    )


def adjustable_shelf_body(name):
    piece = s3d.transform(block(f"{name}_piece", 520.7, 609.6, 6.35), x=304.8, y=3.18, z=0, ry=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx=44.45, sy=44.45, sz=520.7):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
