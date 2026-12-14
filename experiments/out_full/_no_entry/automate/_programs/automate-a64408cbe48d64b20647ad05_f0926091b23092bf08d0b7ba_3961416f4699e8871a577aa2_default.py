import sand3d as s3d


def part_h_assembly():
    part_h = part_h_body()
    sliding_platform = platform(part_h, "sliding_platform", x=600, y=1040, z=300, ry=-90)
    return s3d.assembly("part_h_assembly", part_h, sliding_platform)


def platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_platform = s3d.at(sliding_platform_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_platform, frame, kind="prismatic", range=(-12.8, 67.2))
    return sliding_platform


def part_h_body():
    corner_post_1 = s3d.transform(corner_post("corner_post_1"), x=-640, y=-1040, z=300)
    corner_post_2 = s3d.transform(corner_post("corner_post_2"), x=640, y=1040, z=300)
    corner_post_3 = s3d.transform(corner_post("corner_post_3"), x=-640, y=1040, z=300)
    side_support_bar_1 = s3d.transform(side_support_bar("side_support_bar_1"), x=-620, y=0, z=320)
    side_support_bar_2 = s3d.transform(side_support_bar("side_support_bar_2"), x=620, y=0, z=320)
    headboard = s3d.transform(headboard_part("headboard"), x=0, y=-1060, z=450, rz=90)
    end_support_bar_1 = s3d.transform(end_support_bar("end_support_bar_1"), x=0, y=1020, z=320, rz=90)
    end_support_bar_2 = s3d.transform(end_support_bar("end_support_bar_2"), x=0, y=-1020, z=320, rz=90)
    bed_slat_1 = s3d.transform(bed_slat("bed_slat_1"), x=0, y=0, z=360)
    footboard = s3d.transform(footboard_part("footboard"), x=0, y=1060, z=600, rz=90)
    side_rail_1 = s3d.transform(side_rail("side_rail_1"), x=-660, y=0, z=410)
    corner_post_4 = s3d.transform(corner_post("corner_post_4"), x=640, y=-1040, z=300)
    side_rail_2 = s3d.transform(side_rail("side_rail_2"), x=660, y=0, z=410)
    bed_slat_2 = s3d.transform(bed_slat("bed_slat_2"), x=0, y=500, z=360)
    bed_slat_3 = s3d.transform(bed_slat("bed_slat_3"), x=0, y=-500, z=360)
    return s3d.group(
        "part_h_body",
        corner_post_1,
        corner_post_2,
        corner_post_3,
        side_support_bar_1,
        side_support_bar_2,
        headboard,
        end_support_bar_1,
        end_support_bar_2,
        bed_slat_1,
        footboard,
        side_rail_1,
        corner_post_4,
        side_rail_2,
        bed_slat_2,
        bed_slat_3,
    )


def sliding_platform_body(name):
    sliding_long_rail_1 = s3d.transform(
        sliding_long_rail(f"{name}_sliding_long_rail_1"), x=-150, y=-1050, z=-47.22, ry=90
    )
    sliding_cross_rail_1 = s3d.transform(
        sliding_cross_rail(f"{name}_sliding_cross_rail_1"), x=-150, y=-1980, z=572.78, rx=90, rz=90
    )
    sliding_long_rail_2 = s3d.transform(
        sliding_long_rail(f"{name}_sliding_long_rail_2"), x=-150, y=-1050, z=1192.78, ry=90
    )
    sliding_cross_rail_2 = s3d.transform(
        sliding_cross_rail(f"{name}_sliding_cross_rail_2"), x=-150, y=-120, z=572.78, rx=90, rz=90
    )
    return s3d.group(name, sliding_long_rail_1, sliding_cross_rail_1, sliding_long_rail_2, sliding_cross_rail_2)


def corner_post(name):
    return block(name, sx=80, sy=80, sz=600)


def side_support_bar(name):
    return block(name, sx=40, sy=2000, sz=40)


def sliding_long_rail(name):
    return block(name, sx=40, sy=1900, sz=220)


def sliding_cross_rail(name):
    return block(name, sx=40, sy=1200, sz=220)


def headboard_part(name):
    return block(name, sx=40, sy=1200, sz=300)


def end_support_bar(name):
    return block(name, sx=40, sy=1200, sz=40)


def bed_slat(name):
    return block(name, sx=1280, sy=220, sz=40)


def footboard_part(name):
    return block(name, sx=40, sy=1200, sz=600)


def side_rail(name):
    return block(name, sx=40, sy=2000, sz=220)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
