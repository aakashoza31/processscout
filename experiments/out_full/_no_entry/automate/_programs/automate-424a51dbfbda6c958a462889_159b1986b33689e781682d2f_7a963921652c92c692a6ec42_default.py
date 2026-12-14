import sand3d as s3d


def folding_shelf_support():
    pivot_cheek_carrier = pivot_cheek_carrier_body()
    left_mounting_rail = spinning_mounting_rail(
        pivot_cheek_carrier, "left_mounting_rail", x=-5.79, y=44.78, z=270.26, ry=90
    )
    right_mounting_rail = spinning_mounting_rail(
        pivot_cheek_carrier,
        "right_mounting_rail",
        x=93.2,
        y=31.39,
        z=153.67,
        rx=-90,
        rz=90,
        piece_ry=90,
        piece_rz=-90,
        piece_x=-17.41,
        piece_y=50.46,
        piece_z=-1.25,
    )
    support_arm = arm(left_mounting_rail, "support_arm", x=-138.06, rz=90)
    sliding_carriage = carriage(support_arm, "sliding_carriage", x=-24.91, y=2.5, z=-75, ry=90, rz=180)
    arm_pivot_bushing = spinning_pivot_bushing(support_arm, "arm_pivot_bushing", x=-62.91, y=7.5, z=-45, rx=-90)
    carriage_pivot_bushing = spinning_pivot_bushing(
        sliding_carriage, "carriage_pivot_bushing", x=-30, y=-5, z=4.6, rx=90
    )
    return s3d.assembly(
        "folding_shelf_support",
        pivot_cheek_carrier,
        left_mounting_rail,
        right_mounting_rail,
        support_arm,
        sliding_carriage,
        arm_pivot_bushing,
        carriage_pivot_bushing,
    )


def pivot_cheek_carrier_body():
    support_cheek_1 = support_cheek("support_cheek_1")
    support_cheek_1 = s3d.transform(support_cheek_1, x=-50.79, y=4.87, z=270.26)
    pivot_cheek_piece = pivot_cheek("pivot_cheek")
    pivot_cheek_piece = s3d.transform(pivot_cheek_piece, x=48.2, y=-4.95, z=145.79)
    return s3d.group("pivot_cheek_carrier", support_cheek_1, pivot_cheek_piece)


def spinning_mounting_rail(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=-87.61,
    piece_y=-17.41,
    piece_z=1.25,
    piece_ry=-90,
    piece_rz=0,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(mounting_rail_body(name, x=piece_x, y=piece_y, z=piece_z, ry=piece_ry, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(support_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-12.6, 47.4))
    return body


def spinning_pivot_bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pivot_bushing_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def mounting_rail_body(name, x=-87.61, y=-17.41, z=1.25, ry=-90, rz=0):
    piece = mounting_rail(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=z, ry=ry, rz=rz)
    return s3d.group(name, piece)


def support_arm_body(name):
    piece = support_cheek(f"{name}_piece")
    piece = s3d.transform(piece, x=-39.91, z=-45, ry=-90, rz=-90)
    return s3d.group(name, piece)


def sliding_carriage_body(name):
    piece = sliding_link(f"{name}_piece")
    piece = s3d.transform(piece, x=-30, y=2.5, z=-2.4, rx=-90)
    return s3d.group(name, piece)


def pivot_bushing_body(name):
    piece = pivot_bushing(f"{name}_piece")
    piece = s3d.transform(piece, z=-7.5)
    return s3d.group(name, piece)


def support_cheek(
    name,
    w=90,
    d=90,
    t=15,
    opening_w=40,
    opening_l=60,
    tongue_w=10,
    tongue_t=5,
    bore_d=24,
    bore_y=-23,
    screw_d=5,
    screw_depth=7.5,
    screw_y=8.26,
    screw_pitch=31.65,
    screw_z=-0.11,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    mouth = s3d.at(s3d.extrude("opening", s3d.rect(opening_w, opening_l), t, both=True), y=(d - opening_l) / 2)
    s3d.cut(plate, mouth)
    s3d.hole(plate, bore_d, on=(0, bore_y))
    rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y, screw_z)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y + screw_pitch, 0)
    return plate


def rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d):
    relief = s3d.extrude("rail relief", s3d.rect(tongue_w, opening_l), (t - tongue_t) / 2)
    relief = s3d.at(relief, x=(opening_w + tongue_w) / 2, y=(d - opening_l) / 2, z=tongue_t / 2)
    bottom = s3d.transform(s3d.copy(relief), mirror="z")
    opposite = s3d.transform(s3d.copy(relief), mirror="x")
    opposite_bottom = s3d.transform(s3d.copy(bottom), mirror="x")
    s3d.cut(plate, relief, bottom, opposite, opposite_bottom)


def side_bore(plate, diameter, depth, x, y, z):
    s3d.hole(plate, diameter, depth=depth, on=s3d.Frame((x, y, z), normal=(1, 0, 0)))


def mounting_rail(name, thickness=2.5, width=45, length=206.41, hole_d=4.5, hole_x=30, hole_z=140, row_offset=-17):
    plate = s3d.extrude(name, s3d.rect(thickness, width), length, both=True)
    frames = s3d.grid(2, 2, hole_z, hole_x).turn(ry=90).move(z=row_offset)
    s3d.hole(plate, hole_d, on=frames)
    return plate


def pivot_cheek(
    name,
    width=90,
    depth=90,
    height=35,
    plate_t=15,
    rail_w=15,
    tongue_w=10,
    tongue_t=5,
    pivot_d=24,
    pivot_y=-23,
    hole_d=5,
    hole_pitch=23.33,
    hole_y=24.685,
    hole_z=7.88,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth / 3), plate_t, both=True), y=-depth / 3, z=(plate_t - height) / 2
    )
    base = add_rails(base, width, depth, height, plate_t, rail_w, tongue_w, tongue_t)
    s3d.hole(base, pivot_d, on=s3d.Frame((0, pivot_y, -height / 2 + plate_t)), depth=plate_t)
    drill_cheek(base, width, rail_w, hole_d, hole_pitch, hole_y, hole_z)
    return base


def add_rails(ob, width, depth, height, plate_t, rail_w, tongue_w, tongue_t):
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_w, depth * 2 / 3), plate_t, both=True),
        x=-width / 2 + rail_w / 2,
        y=depth / 6,
        z=(plate_t - height) / 2,
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, depth * 2 / 3), tongue_t, both=True),
        x=-width / 2 + rail_w + tongue_w / 2,
        y=depth / 6,
        z=-height / 2 + plate_t / 2,
    )
    other = s3d.transform(s3d.copy(tongue), mirror="x")
    cheek = s3d.at(
        s3d.extrude("cheek", s3d.rect(rail_w, depth / 2), height - plate_t, both=True),
        x=width / 2 - rail_w / 2,
        y=depth / 4,
        z=plate_t / 2,
    )
    return s3d.join(ob, rail, twin, tongue, other, cheek)


def drill_cheek(ob, width, rail_w, diameter, pitch, y, z):
    frame = s3d.Frame((width / 2, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=rail_w)


def sliding_link(name, length=60, width=30, thickness=15, bore_d=24, bore_y=-7, end_land=20, groove_h=5):
    body = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    groove = s3d.extrude("end_groove", s3d.rect(length / 2 - end_land, width + 2), groove_h, both=True)
    left_groove = s3d.at(s3d.copy(groove), x=-(length / 2 + end_land) / 2)
    right_groove = s3d.at(s3d.copy(groove), x=(length / 2 + end_land) / 2)
    s3d.cut(body, left_groove, right_groove)
    s3d.hole(body, bore_d, on=(0, bore_y))
    return body


def pivot_bushing(name):
    ob = s3d.extrude(name, s3d.circle(24), 15, both=True)
    s3d.hole(ob, 18)
    return s3d.at(ob)
