import sand3d as s3d


def adjustable_fixture():
    part_c = part_c_body()
    upper_carriage = carriage(part_c, "upper_carriage", x=-457.15, y=266.68, z=44.42)
    rail_carriage = longitudinal_carriage(part_c, "rail_carriage", x=457.25, y=-285.77, z=88.87, rx=90)
    cross_rail_carriage = carriage(
        rail_carriage,
        "cross_rail_carriage",
        x=-457.2,
        y=-88.9,
        z=-19.05,
        ry=90,
        piece_rx=90,
        piece_rz=0,
        piece_x=266.7,
        piece_y=44.45,
        range=(-438.1, 438.2),
    )
    side_rail_carriage = carriage(
        rail_carriage, "side_rail_carriage", y=-44.45, z=-19.05, rx=90, rz=-180, range=(-8.9, 8.9)
    )
    moving_block = adjustable_support(rail_carriage, "moving_block", x=-457.2, z=19.05, ry=90)
    return s3d.assembly(
        "adjustable_fixture",
        part_c,
        upper_carriage,
        rail_carriage,
        cross_rail_carriage,
        side_rail_carriage,
        moving_block,
    )


def carriage(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=19.05,
    piece_y=-266.7,
    piece_rx=0,
    piece_rz=90,
    range=(0, 876.3),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(carriage_body(name, x=piece_x, y=piece_y, rx=piece_rx, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    return body


def longitudinal_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rail_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-571.5, 0))
    return body


def adjustable_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(moving_block_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 457.2))
    return body


def part_c_body():
    long_rail_2 = s3d.transform(block("part_c_body_long_rail_2", 914.4, 38.1, 88.9), x=0.05, y=285.73, z=44.42)
    support_block_2 = s3d.transform(support_block("part_c_body_support_block_2"), x=228.65, y=-0.02, z=527.02)
    return s3d.group("part_c_body", long_rail_2, support_block_2)


def carriage_body(name, x=19.05, y=-266.7, rx=0, rz=90):
    piece = s3d.transform(block(f"{name}_piece"), x=x, y=y, rx=rx, rz=rz)
    return s3d.group(name, piece)


def rail_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 914.4, 38.1, 88.9), x=-457.2, y=-44.45, rx=90)
    return s3d.group(name, piece)


def moving_block_body(name):
    piece = s3d.transform(support_block(f"{name}_piece"), x=304.8, y=438.15, z=-228.6, ry=-90, rz=-90)
    return s3d.group(name, piece)


def block(name, sx=533.4, sy=38.1, sz=88.9):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def support_block(name, width=457.2, depth=609.6, height=876.3, wall=50.8, foot=127, upper_opening=165.1):
    ob = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    lower_opening = height - foot - upper_opening - 2 * wall
    front = s3d.bbox(ob, "-Y")
    ob = front_recess(ob, front, width - 2 * wall, lower_opening, -height / 2 + foot + lower_opening / 2, wall)
    ob = front_recess(ob, front, width - 2 * wall, upper_opening, height / 2 - wall - upper_opening / 2, wall)
    return ob


def front_recess(block, front, width, height, elevation, depth):
    return s3d.pocket(block, s3d.rect(width, height), depth=depth, on=front.move(y=elevation))
