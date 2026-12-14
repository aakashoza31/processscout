import sand3d as s3d


def sawhorse():
    part_d = part_d_body()
    sliding_leg = braced_leg(part_d, "sliding_leg", x=457.18, y=-286.47, z=306.64, rx=165)
    platform_carriage = work_surface(part_d, "platform_carriage", x=-495.32, y=-51.33, z=443.1, rx=-89.8)
    opposite_leg = support_leg(part_d, "opposite_leg", x=457.18, y=10.08, z=641.06, rx=-145)
    return s3d.assembly("sawhorse", part_d, sliding_leg, platform_carriage, opposite_leg)


def braced_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_leg_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-142.4, 0))
    return body


def work_surface(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(platform_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-150.8, 241))
    return body


def support_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(opposite_leg_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-159.8, 0))
    return body


def part_d_body():
    top_rail_1 = s3d.transform(block("top_rail_1", 412.75, 88.9, 38.1), x=250.81, y=-194.79, z=648.68, rx=10)
    top_rail_2 = s3d.transform(block("top_rail_2", 412.75, 88.9, 38.1), x=-250.84, y=-32.2, z=677.35, rx=10)
    spacer_block_1 = s3d.transform(block("spacer_block_1", 88.9, 254, 38.1), x=88.88, y=-106.88, z=625.49, rx=10)
    sawhorse_leg_1 = s3d.transform(block("sawhorse_leg_1", 88.9, 38.1, 635), x=-412.77, y=-303.25, z=317.64, rx=-15)
    notched_stretcher_1 = s3d.transform(
        notched_stretcher("notched_stretcher_1"), x=-0.02, y=-3.99, z=604.95, rx=-10, rz=180
    )
    cross_brace_1 = s3d.transform(
        block("cross_brace_1", 88.9, 457.2, 38.1), x=-349.27, y=-43.28, z=487.58, rx=90, ry=89.8, rz=90
    )
    sawhorse_leg_2 = s3d.transform(block("sawhorse_leg_2", 88.9, 38.1, 635), x=-412.77, y=196.11, z=408.59, rx=35)
    spacer_block_2 = s3d.transform(block("spacer_block_2", 88.9, 254, 38.1), x=-88.92, y=-106.88, z=625.49, rx=10)
    top_rail_3 = s3d.transform(block("top_rail_3", 412.75, 88.9, 38.1), x=-250.84, y=-194.79, z=648.68, rx=10)
    top_rail_4 = s3d.transform(block("top_rail_4", 412.75, 88.9, 38.1), x=250.81, y=-32.2, z=677.35, rx=10)
    cross_brace_3 = s3d.transform(
        block("cross_brace_3", 88.9, 457.2, 38.1), x=-476.27, y=-43.28, z=487.58, rx=90, ry=89.8, rz=90
    )
    angled_support_1 = s3d.transform(angled_support("angled_support_1"), x=412.73, y=-99.39, z=626.81, rx=10)
    angled_support_2 = s3d.transform(angled_support("angled_support_2"), x=-412.77, y=-99.39, z=626.81, rx=10)
    notched_stretcher_2 = s3d.transform(notched_stretcher("notched_stretcher_2"), x=-0.02, y=-181.56, z=573.63, rx=10)
    return s3d.group(
        "part_d",
        top_rail_1,
        top_rail_2,
        spacer_block_1,
        sawhorse_leg_1,
        notched_stretcher_1,
        cross_brace_1,
        sawhorse_leg_2,
        spacer_block_2,
        top_rail_3,
        top_rail_4,
        cross_brace_3,
        angled_support_1,
        angled_support_2,
        notched_stretcher_2,
    )


def sliding_leg_body(name):
    leg = s3d.transform(block(f"{name}_sawhorse_leg", 88.9, 38.1, 635), x=-44.45, y=19.05)
    brace = s3d.transform(
        block(f"{name}_cross_brace", 88.9, 457.2, 38.1), x=19.05, y=-185.83, z=-10.98, rx=90, ry=65, rz=90
    )
    return s3d.group(name, leg, brace)


def platform_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 406.4, 165.1, 12.7), x=82.55, y=6.35, ry=90, rz=90)
    return s3d.group(name, piece)


def opposite_leg_body(name):
    piece = s3d.transform(block(f"{name}_piece", 88.9, 38.1, 635), x=-44.45, y=-19.05, z=317.5)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def notched_stretcher(name, length=914.4, width=88.9, height=38.1):
    bar = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    return s3d.cut(bar, s3d.extrude("end_reliefs", s3d.rect(length * 0.12, width * 0.04), height * 0.12, both=True))


def angled_support(name, width=88.9, length=233.68, height=38.1):
    inset = height * 0.42 / 0.91
    section = s3d.poly(
        [
            (-height / 2, -length / 2 + inset),
            (height / 2, -length / 2),
            (height / 2, length / 2),
            (-height / 2, length / 2 - inset),
        ]
    )
    body = s3d.extrude(name, section, width, both=True)
    return s3d.at(body, ry=90)
