import sand3d as s3d


def articulated_panel_mount():
    part_a = part_a_body()
    linkage_carriage = linkage(part_a, "linkage_carriage", x=76.11, y=90.98, z=38.14, rz=30.74)
    large_plate_carrier = large_panel_mount(part_a, "large_plate_carrier", x=-166.76, y=-53.46, z=628.69, rz=30.74)
    small_plate_carrier = small_panel_mount(
        linkage_carriage, "small_plate_carrier", x=-242.87, y=144.44, z=19.05, rz=-30.74
    )
    drive_rod_carrier = drive_rod_mount(linkage_carriage, "drive_rod_carrier", x=-242.87, y=144.44, rx=-180, rz=149.26)
    return s3d.assembly(
        "articulated_panel_mount", part_a, linkage_carriage, large_plate_carrier, small_plate_carrier, drive_rod_carrier
    )


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    linkage_carriage = s3d.at(linkage_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", linkage_carriage, frame, kind="continuous")
    return linkage_carriage


def large_panel_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    large_plate_carrier = s3d.at(large_plate_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", large_plate_carrier, frame, kind="continuous")
    return large_plate_carrier


def small_panel_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    small_plate_carrier = s3d.at(small_plate_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", small_plate_carrier, frame, kind="continuous")
    return small_plate_carrier


def drive_rod_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_rod_carrier = s3d.at(drive_rod_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", drive_rod_carrier, frame, kind="continuous")
    return drive_rod_carrier


def part_a_body():
    long_pivot_link_2 = s3d.transform(long_pivot_link("long_pivot_link_2"), x=76.11, y=90.98, z=28.61, rz=30.74)
    fixed_crossbar = s3d.transform(
        block("fixed_crossbar", 609.6, 38.1, 19.05), x=293.07, y=253.25, z=323.89, ry=90, rz=-59.26
    )
    long_pivot_link_3 = s3d.transform(long_pivot_link("long_pivot_link_3"), x=76.11, y=90.98, z=619.16, rz=30.74)
    return s3d.group("part_a_body", long_pivot_link_2, fixed_crossbar, long_pivot_link_3)


def linkage_carriage_body(name):
    piece1 = s3d.transform(long_pivot_link(f"{name}_long_pivot_link_1"), z=9.53, rz=-30.74)
    crossbar = s3d.transform(
        block(f"{name}_short_crossbar", 571.5, 38.1, 19.05), x=216.96, y=-162.27, z=285.75, ry=90, rz=59.26
    )
    piece2 = s3d.transform(long_pivot_link(f"{name}_long_pivot_link_2"), z=561.98, rz=-30.74)
    return s3d.group(name, piece1, crossbar, piece2)


def large_plate_carrier_body(name):
    piece1 = s3d.transform(short_pivot_link(f"{name}_short_pivot_link_1"), x=188.68, y=88.95, z=-619.12, rz=25.24)
    piece2 = s3d.transform(short_pivot_link(f"{name}_short_pivot_link_2"), x=188.68, y=88.95, z=9.53, rz=25.24)
    plate = s3d.transform(
        block(f"{name}_large_mounting_plate", 647.7, 241.3, 19.05), x=276.15, y=161.78, z=-304.8, ry=90, rz=-64.76
    )
    return s3d.group(name, piece1, piece2, plate)


def small_plate_carrier_body(name):
    piece1 = s3d.transform(short_pivot_link(f"{name}_short_pivot_link_1"), x=-65.68, y=-197.98, z=523.88, rz=-108.35)
    piece2 = s3d.transform(short_pivot_link(f"{name}_short_pivot_link_2"), x=-65.68, y=-197.98, z=9.53, rz=-108.35)
    spacer1 = s3d.transform(
        block(f"{name}_link_spacer_1", 241.3, 57.15, 19.05), x=-127.5, y=-293.55, z=-28.57, rx=90, rz=71.65
    )
    spacer2 = s3d.transform(
        block(f"{name}_link_spacer_2", 241.3, 57.15, 19.05), x=-127.5, y=-293.55, z=561.97, rx=90, rz=71.65
    )
    plate = s3d.transform(
        block(f"{name}_small_mounting_plate", 533.4, 241.3, 19.05), x=-127.5, y=-293.55, z=266.7, ry=90, rz=-18.35
    )
    return s3d.group(name, piece1, piece2, spacer1, spacer2, plate)


def drive_rod_carrier_body(name):
    piece = s3d.transform(vertical_drive_rod(f"{name}_piece"), z=-285.75)
    return s3d.group(name, piece)


def long_pivot_link(name, length=609.6, width=38.1, thickness=19.05, end_x=285.52, bore_d=19.05, shaft_d=38.55):
    link = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    s3d.hole(link, bore_d, on=[(-282.57, 0), (0, 0)])
    return link


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def short_pivot_link(name, length=461.64, width=38.1, thickness=19.05, bore_d=19.05, boss_d=38.55):
    end_x = -length / 2 + boss_d / 2
    bar_length = length - boss_d / 2
    bar_center = (end_x + length / 2) / 2
    bar = s3d.at(s3d.extrude("bar", s3d.rect(bar_length, width), thickness, both=True), x=bar_center)
    boss = s3d.at(s3d.extrude("round_end", s3d.circle(boss_d), thickness, both=True), x=end_x)
    link = s3d.join(bar, boss)
    s3d.hole(link, bore_d, on=[(-208.6, 0)])
    return link


def vertical_drive_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(19.05), 571.5, both=True))
