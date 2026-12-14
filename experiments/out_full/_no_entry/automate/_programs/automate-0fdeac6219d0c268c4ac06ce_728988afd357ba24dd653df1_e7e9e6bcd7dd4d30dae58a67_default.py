import sand3d as s3d


def xy_gantry():
    fixed_rail_mount = fixed_rail_mount_body()
    moving_gantry = gantry_structure(fixed_rail_mount, "moving_gantry", x=-49.59, y=135.55, z=13.5, ry=90)
    gantry_carriage = carriage_pair(moving_gantry, "gantry_carriage", y=-98.45, z=-3.95, ry=-90, rz=-90)
    cross_rail = guide_rail(moving_gantry, "cross_rail", y=-271, z=85.2, rz=180)
    crossbeam = gantry_structure(
        gantry_carriage,
        "crossbeam",
        x=7.94,
        y=-26.5,
        rx=90,
        rz=90,
        piece_carriage_1_rx=180,
        piece_carriage_1_ry=0,
        piece_carriage_1_x=3.95,
        piece_carriage_1_y=0,
        piece_carriage_1_z=166.62,
        piece_carriage_2_rx=180,
        piece_carriage_2_ry=0,
        piece_carriage_2_rz=90,
        piece_carriage_2_x=3.95,
        piece_carriage_2_y=0,
        piece_carriage_2_z=-78.38,
        piece_rail_ry=90,
        piece_rail_rz=0,
        piece_rail_x=4,
        piece_rail_y=0,
        piece_rail_z=39.12,
        range=(-25.5, 25.5),
    )
    left_guide = guide_rail(crossbeam, "left_guide", x=3.95, z=174.62, rx=90, rz=-180)
    right_guide = guide_rail(crossbeam, "right_guide", x=3.95, z=-70.38, rx=90, rz=180)
    return s3d.assembly(
        "xy_gantry", fixed_rail_mount, moving_gantry, gantry_carriage, cross_rail, crossbeam, left_guide, right_guide
    )


def fixed_rail_mount_body():
    rail_1 = s3d.transform(rail("rail_1"), x=-1.51, y=131.55, z=13.5, rx=90)
    return s3d.group("fixed_rail_mount", rail_1)


def gantry_structure(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_rail_x=0,
    piece_rail_y=-135.5,
    piece_rail_z=0.05,
    piece_rail_ry=0,
    piece_rail_rz=90,
    piece_carriage_1_x=0,
    piece_carriage_1_y=-263,
    piece_carriage_1_z=0,
    piece_carriage_1_rx=0,
    piece_carriage_1_ry=90,
    piece_carriage_2_x=0,
    piece_carriage_2_y=-8,
    piece_carriage_2_z=0,
    piece_carriage_2_rx=0,
    piece_carriage_2_ry=90,
    piece_carriage_2_rz=-90,
    range=(-51.7, 147.9),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(
        rail_body(
            name,
            piece_rail_x,
            piece_rail_y,
            piece_rail_z,
            piece_rail_ry,
            piece_rail_rz,
            piece_carriage_1_x,
            piece_carriage_1_y,
            piece_carriage_1_z,
            piece_carriage_1_rx,
            piece_carriage_1_ry,
            piece_carriage_2_x,
            piece_carriage_2_y,
            piece_carriage_2_z,
            piece_carriage_2_rx,
            piece_carriage_2_ry,
            piece_carriage_2_rz,
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=range)
    return role


def carriage_pair(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(gantry_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=(-146.9, 72.7))
    return role


def guide_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(rail_body_(name), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=(-24.5, 24.5))
    return role


def rail_body(
    name,
    rail_x=0,
    rail_y=-135.5,
    rail_z=0.05,
    rail_ry=0,
    rail_rz=90,
    carriage_1_x=0,
    carriage_1_y=-263,
    carriage_1_z=0,
    carriage_1_rx=0,
    carriage_1_ry=90,
    carriage_2_x=0,
    carriage_2_y=-8,
    carriage_2_z=0,
    carriage_2_rx=0,
    carriage_2_ry=90,
    carriage_2_rz=-90,
):
    rail_piece = s3d.transform(rail(f"{name}_rail"), x=rail_x, y=rail_y, z=rail_z, ry=rail_ry, rz=rail_rz)
    carriage_1_piece = s3d.transform(
        carriage(f"{name}_carriage_1"),
        x=carriage_1_x,
        y=carriage_1_y,
        z=carriage_1_z,
        rx=carriage_1_rx,
        ry=carriage_1_ry,
        rz=90,
    )
    carriage_2_piece = s3d.transform(
        carriage(f"{name}_carriage_2"),
        x=carriage_2_x,
        y=carriage_2_y,
        z=carriage_2_z,
        rx=carriage_2_rx,
        ry=carriage_2_ry,
        rz=carriage_2_rz,
    )
    return s3d.group(name, rail_piece, carriage_1_piece, carriage_2_piece)


def gantry_carriage_body(name):
    carriage_1_piece = s3d.transform(carriage(f"{name}_carriage_1"), x=8, ry=90)
    carriage_2_piece = s3d.transform(carriage(f"{name}_carriage_2"), x=7.94, y=-18.5, rx=-90)
    return s3d.group(name, carriage_1_piece, carriage_2_piece)


def rail_body_(name):
    piece = s3d.transform(rail(f"{name}_piece"), y=-4, z=-37.05, ry=90, rz=-90)
    return s3d.group(name, piece)


def rail(name, length=245, width=12, height=8, hole_d=6, pitch=25):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.hole(body, hole_d, depth=3.5, on=s3d.grid(10, 1, pitch))
    small = [
        s3d.Frame((-112.5, 0, -2.25)),
        s3d.Frame((-87.5, 0, -2.25)),
        s3d.Frame((-62.5, 0, -2.25)),
        s3d.Frame((-37.5, 0, -2.25)),
        s3d.Frame((-12.5, 0, -2.25)),
        s3d.Frame((12.5, 0, -2.25)),
        s3d.Frame((37.5, 0, -2.25)),
        s3d.Frame((62.5, 0, -2.25)),
        s3d.Frame((87.5, 0, -2.25)),
        s3d.Frame((112.5, 0, -2.25)),
    ]
    drill_small(body, small)
    cross = [s3d.Frame((0, -6, 1), normal=(1, 0, 0)), s3d.Frame((0, 6, 1), normal=(1, 0, 0))]
    s3d.hole(body, 2, depth=length, on=cross)
    return body


def drill_small(body, frames):
    s3d.hole(body, 3.5, depth=3.5, on=frames)


def carriage(name, w=45.4, d=27, h=10, bore=2.5, shaft_d=0.7, shaft_l=32.4):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    channel = s3d.at(s3d.box("channel", w, 12.2, h / 2 + 0.1), z=-h / 2)
    s3d.cut(plate, channel)
    s3d.hole(plate, bore, depth=3, on=s3d.ring(4, 14.14, start=45).move(z=3))
    s3d.chamfer(plate, 0.5, edges="top bottom")
    shaft_a = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), x=-shaft_l / 2, y=-6.1, z=-3, ry=90)
    shaft_b = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), x=-shaft_l / 2, y=6.1, z=-3, ry=90)
    s3d.join(plate, shaft_a, shaft_b)
    return plate
