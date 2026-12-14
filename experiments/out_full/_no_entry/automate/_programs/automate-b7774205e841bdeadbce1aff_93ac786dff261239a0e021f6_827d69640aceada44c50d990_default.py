import sand3d as s3d


def part_a_assembly():
    lower_left_brace = lower_left_brace_body()
    lower_rail = rail(lower_left_brace, "lower_rail", x=624.73, y=125, z=70.02, rx=180, ry=-75.35, rz=180)
    part_d_body = upright(lower_rail, "part_d_body", x=655.67, z=2231.42, ry=75.35, rz=180)
    part_b_body = cross_rail(part_d_body, "part_b_body", z=-1515, rx=-180)
    depth_rail = cross_rail(part_b_body, "depth_rail", y=-125, z=150, rx=-90, piece_rx=90, piece_y=75, piece_z=-125)
    part_e_body = side_upright(part_b_body, "part_e_body", x=3400, y=-125)
    far_right_upright = upright(depth_rail, "far_right_upright", y=150, z=-125, rx=90)
    far_left_upright = side_upright(depth_rail, "far_left_upright", x=3400, y=150, z=-125, rx=90, piece_y=0)
    far_bottom_rail = rail(
        far_right_upright, "far_bottom_rail", z=-1515, piece_rx=0, piece_ry=0, piece_rz=0, piece_x=1171.5, piece_z=-70
    )
    far_lower_brace = brace(far_bottom_rail, "far_lower_brace", x=3424.91, z=217.61, ry=75.35)
    return s3d.assembly(
        "part_a_assembly",
        lower_left_brace,
        lower_rail,
        part_d_body,
        part_b_body,
        depth_rail,
        part_e_body,
        far_right_upright,
        far_left_upright,
        far_bottom_rail,
        far_lower_brace,
    )


def rail(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=291.66,
    piece_z=1115.71,
    piece_rx=180,
    piece_ry=75.35,
    piece_rz=180,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rail_body(name, piece_x, piece_z, piece_rx, piece_ry, piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def upright(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_d_body_(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def cross_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_y=0, piece_z=75, piece_rx=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body_(name, piece_y, piece_z, piece_rx), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def side_upright(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_y=125):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_e_body_(name, piece_y), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def brace(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(far_lower_brace_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def lower_left_brace_body():
    piece = angled_brace("lower_left_brace_piece")
    piece = s3d.transform(piece, x=1137.25, y=125, z=357.63, ry=-29.3)
    return s3d.group("lower_left_brace", piece)


def rail_body(name, x=291.66, z=1115.71, rx=180, ry=75.35, rz=180):
    piece = bottom_rail_part(f"{name}_piece")
    piece = s3d.transform(piece, x=x, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def part_d_body_(name):
    piece = part_d(f"{name}_piece")
    piece = s3d.transform(piece, x=70, z=-757.5)
    return s3d.group(name, piece)


def part_b_body_(name, y=0, z=75, rx=0):
    piece = block(f"{name}_piece", 3400, 250, 150)
    piece = s3d.transform(piece, x=1700, y=y, z=z, rx=rx)
    return s3d.group(name, piece)


def part_e_body_(name, y=125):
    piece = part_e(f"{name}_piece")
    piece = s3d.transform(piece, x=-70, y=y, z=-531)
    return s3d.group(name, piece)


def far_lower_brace_body(name):
    piece = angled_brace(f"{name}_piece")
    piece = s3d.transform(piece, x=-148.64, z=-568.59, rx=180, ry=-75.35, rz=180)
    return s3d.group(name, piece)


def angled_brace(name, length=1212, width=250, height=140):
    half_length = length / 2
    half_height = height / 2
    left_run = half_height * 0.25 / 0.97
    right_run = half_height * 0.51 / 0.86
    profile = s3d.poly(
        [
            (-half_length, -half_height),
            (-half_length + left_run, half_height),
            (half_length - right_run, half_height),
            (half_length, -half_height),
        ]
    )
    brace = s3d.extrude(name, profile, width, both=True)
    return s3d.at(brace, rx=90)


def block(name, sx=3400, sy=250, sz=150):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def part_e(name, w=140, d=250, h=1062):
    rise = w * 0.593
    profile = s3d.poly([(-w / 2, rise), (w / 2, 0), (w / 2, h), (-w / 2, h)])
    body = s3d.extrude(name, profile, d, both=True)
    return s3d.at(body, rx=90, z=-h / 2)


def bottom_rail_part(name):
    return block(name, 2343, 250, 140)


def part_d(name):
    return block(name, 140, 250, 1515)
