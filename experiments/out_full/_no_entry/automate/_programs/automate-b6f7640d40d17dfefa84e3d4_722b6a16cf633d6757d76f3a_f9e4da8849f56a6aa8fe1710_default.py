import sand3d as s3d


def loop_bracket_rack():
    part_b = part_b_body()
    first_bracket_carriage = bracket_carriage(
        part_b, "first_bracket_carriage", x=-75, y=-11.9, z=17.55, rx=-90, piece_z=-140
    )
    second_bracket_carriage = bracket_carriage(
        part_b,
        "second_bracket_carriage",
        x=-75,
        y=-11.9,
        z=17.55,
        rx=180,
        piece_rz=-165,
        piece_x=-11.58,
        piece_y=-3.15,
        piece_z=-88,
        range=(0, 14),
    )
    third_bracket_carriage = bracket_carriage(
        part_b,
        "third_bracket_carriage",
        x=-72,
        y=-11.9,
        z=17.55,
        rx=-105,
        piece_rz=-90,
        piece_x=0.05,
        piece_y=-12,
        range=(-1.1, 28.1),
    )
    fourth_bracket_carriage = bracket_carriage(
        part_b,
        "fourth_bracket_carriage",
        x=-75,
        y=-11.9,
        z=17.55,
        rx=180,
        piece_rz=-165,
        piece_x=-11.58,
        piece_y=-3.15,
        piece_z=-62,
        range=(0, 14),
    )
    fifth_bracket_carriage = bracket_carriage(
        part_b,
        "fifth_bracket_carriage",
        x=-46,
        y=-11.9,
        z=17.55,
        rx=-105,
        piece_rz=-90,
        piece_x=0.05,
        piece_y=-12,
        range=(-1.1, 28.1),
    )
    sixth_bracket_carriage = bracket_carriage(
        part_b, "sixth_bracket_carriage", x=-75, y=-11.9, z=17.55, rx=-90, piece_z=-114
    )
    return s3d.assembly(
        "loop_bracket_rack",
        part_b,
        first_bracket_carriage,
        second_bracket_carriage,
        third_bracket_carriage,
        fourth_bracket_carriage,
        fifth_bracket_carriage,
        sixth_bracket_carriage,
    )


def bracket_carriage(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=3.15,
    piece_y=-11.58,
    piece_z=-7,
    piece_rz=-75,
    range=(0, 17.5),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(bracket_carriage_body(f"{name}", piece_x, piece_y, piece_z, piece_rz), on=frame.turn(ry=-90))
    slide = s3d.local(parent, x, y, z, rx, ry, rz)
    s3d.joint(f"{name}_slide", carriage, slide, kind="prismatic", range=range)
    frame_2 = frame.turn(ry=-90)
    s3d.joint(f"{name}_spin", carriage, frame_2, kind="continuous")
    return carriage


def part_b_body():
    rail = s3d.transform(notched_rail("a_notched_rail"), y=0.1, z=10)
    rod = s3d.transform(guide_rod("a_guide_rod"), y=-11.9, z=17.55, rz=90)
    return s3d.group("part_b_body", rail, rod)


def bracket_carriage_body(name, x=3.15, y=-11.58, z=-7, rz=-75):
    piece = s3d.transform(loop_bracket(f"{name}_piece"), x=x, y=y, z=z, rx=0, ry=90, rz=rz)
    return s3d.group(name, piece)


def loop_bracket(
    name,
    w=14,
    d=5,
    h=30,
    outer_r=4,
    opening_w=8.1,
    inner_r=3,
    opening_top=12.25,
    opening_bottom=-6.12,
    bore_d=2.9,
    bore_y=-0.05,
    bore_z=-12,
):
    outline = crowned_outline(w, -h / 2, h / 2, outer_r)
    part = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    loop_opening(part, opening_w, opening_bottom, opening_top, inner_r, d)
    cross_bore(part, w, bore_d, bore_y, bore_z)
    return part


def crowned_outline(w, bottom, top, r):
    return s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (w / 2, top - r),
            s3d.arc(center=(w / 2 - r, top - r), r=r, start=0, end=90),
            (-w / 2 + r, top),
            s3d.arc(center=(-w / 2 + r, top - r), r=r, start=90, end=180),
        ]
    )


def loop_opening(part, w, bottom, top, r, depth):
    profile = crowned_outline(w, bottom, top, r)
    return s3d.pocket(part, profile, depth=depth, on=s3d.Frame((0, -depth / 2, 0), (0, -1, 0)))


def cross_bore(part, width, diameter, y, z):
    return s3d.hole(part, diameter, on=s3d.Frame((-width / 2, y, z), (-1, 0, 0)), depth=width)


def notched_rail(
    name,
    length=150,
    depth=30,
    height=20,
    notch_pitch=26,
    notch_width=14,
    notch_depth=5,
    bore_d=2.9,
    bore_length=8,
    bore_y=-12,
    bore_z=7.55,
):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch_pattern(rail, depth, height, notch_pitch, notch_width, notch_depth)
    notched_rail_cross_bore(
        rail, bore_d, bore_length, -notch_pitch * 2 - (notch_pitch - notch_width) / 2, bore_y, bore_z
    )
    return rail


def notch_pattern(rail, depth, height, pitch, width, recess):
    frames = s3d.grid(6, 1, pitch, on=s3d.Frame((0, 0, height / 2)))
    return s3d.pocket(rail, s3d.rect(width, depth), depth=recess, on=frames)


def notched_rail_cross_bore(rail, diameter, length, x, y, z):
    return s3d.hole(rail, diameter, depth=length, on=s3d.Frame((x, y, z), normal=(-1, 0, 0)))


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.9), 150.0, both=True), rx=90)
