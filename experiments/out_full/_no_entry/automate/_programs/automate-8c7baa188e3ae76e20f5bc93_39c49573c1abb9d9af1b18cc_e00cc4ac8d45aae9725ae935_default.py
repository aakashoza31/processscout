import sand3d as s3d


def extendable_work_table():
    table_base = table_base_body()
    sliding_extension = table_extension(table_base, "sliding_extension", x=-685.8, y=-19, z=743, rx=-90)
    return s3d.assembly("extendable_work_table", table_base, sliding_extension)


def table_extension(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    child = s3d.at(sliding_extension_body(name), on=frame)
    s3d.joint(f"{name}_slide", child, frame, kind="prismatic", range=(0, 762))
    return child


def table_base_body():
    leg1 = s3d.transform(table_leg("table_leg_1"), x=704.85, y=660.45, z=381.05)
    leg2 = s3d.transform(table_leg("table_leg_2"), x=704.85, y=25.45, z=381.05)
    leg3 = s3d.transform(table_leg("table_leg_3"), x=-704.85, y=660.45, z=381.05)
    rail = s3d.transform(long_apron_rail("long_apron_rail"), x=0, y=723.95, z=717.6)
    top = s3d.transform(tabletop("tabletop"), x=0, y=362, z=771.58)
    side5 = s3d.transform(side_apron_rail("side_apron_rail_5"), x=-742.95, y=342.95, z=717.6)
    leg4 = s3d.transform(table_leg("table_leg_4"), x=-704.85, y=25.45, z=381.05)
    side6 = s3d.transform(side_apron_rail("side_apron_rail_6"), x=742.95, y=342.95, z=717.6)
    return s3d.group("table_base", leg1, leg2, leg3, rail, top, side5, leg4, side6)


def sliding_extension_body(name):
    panel = s3d.transform(block(f"{name}_extension_panel", 508, 723.9, 19.05), x=254, y=9.52, z=-361.95, rx=90)
    rail1 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_1"), x=450.85, y=381, z=-679.45)
    rail2 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_2"), x=57.15, y=381, z=-44.45)
    rail3 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_3"), x=57.15, y=381, z=-679.45)
    rail4 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_4"), x=488.95, y=63.5, z=-361.95, rx=90)
    rail5 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_5"), x=19.05, y=63.5, z=-361.95, rx=90)
    rail6 = s3d.transform(side_apron_rail(f"{name}_side_apron_rail_6"), x=450.85, y=381, z=-44.45)
    return s3d.group(name, panel, rail1, rail2, rail3, rail4, rail5, rail6)


def table_leg(name, sx=38.1, sy=88.9, sz=762):
    return block(name, sx, sy, sz)


def extension_panel(name, sx=508, sy=723.9, sz=19.05):
    return block(name, sx, sy, sz)


def long_apron_rail(name, sx=1524, sy=38.1, sz=88.9):
    return block(name, sx, sy, sz)


def side_apron_rail(name, sx=38.1, sy=723.9, sz=88.9):
    return block(name, sx, sy, sz)


def tabletop(name, sx=1524, sy=762, sz=19.05):
    return block(name, sx, sy, sz)


def block(name, sx=38.1, sy=88.9, sz=762):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
