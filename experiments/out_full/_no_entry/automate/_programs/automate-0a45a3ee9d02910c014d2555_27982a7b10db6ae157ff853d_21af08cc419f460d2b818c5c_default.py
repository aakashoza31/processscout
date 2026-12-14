import sand3d as s3d


def table():
    part_a = part_a_body()
    adjustable_leg = leg(part_a, "adjustable_leg", x=97.05, y=-56.07, z=76.3)
    return s3d.assembly("table", part_a, adjustable_leg)


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_leg = s3d.at(adjustable_leg_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_leg, frame, kind="prismatic", range=(-0.1, 13.1))
    return adjustable_leg


def part_a_body():
    tabletop = s3d.transform(block("part_a_tabletop", 194.67, 112.18, 12.7), x=-0.28, y=0.02, z=83)
    table_leg_1 = s3d.transform(block("part_a_table_leg_1", 12.7, 6.35, 76.2), x=-91.27, y=-52.9, z=38.55)
    table_leg_2 = s3d.transform(block("part_a_table_leg_2", 12.7, 6.35, 76.2), x=-91.31, y=52.99, z=38.07)
    table_leg_4 = s3d.transform(block("part_a_table_leg_4", 12.7, 6.35, 76.2), x=91.28, y=52.83, z=38.48)
    return s3d.group("part_a_body", tabletop, table_leg_1, table_leg_2, table_leg_4)


def adjustable_leg_body(name):
    piece = s3d.transform(block(f"{name}_piece", 12.7, 6.35, 76.2), x=-6.35, y=3.17, z=-38.1)
    return s3d.group(name, piece)


def block(name, sx=194.67, sy=112.18, sz=12.7):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
