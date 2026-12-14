import sand3d as s3d


def pivot_bracket_assembly():
    pivot_support = pivot_support_body()
    upper_bracket = bracket(
        pivot_support,
        "upper_bracket",
        x=14.3,
        y=3.36,
        z=30.36,
        rx=-14.8,
        ry=-43,
        rz=-68.82,
        piece_rz=-45,
        piece_x=3.54,
        piece_y=3.54,
        piece_z=13,
    )
    rear_bracket = bracket(pivot_support, "rear_bracket", x=-34.7, y=-12.9, z=14.1, ry=-90, piece_rx=-90)
    lower_bracket = bracket(pivot_support, "lower_bracket", x=-3.7, y=-12.9, z=14.1, rx=-90, ry=45, rz=90, piece_rx=180)
    return s3d.assembly("pivot_bracket_assembly", pivot_support, upper_bracket, rear_bracket, lower_bracket)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=0, piece_y=-5, piece_z=-13, piece_rx=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body_obj = s3d.at(
        bracket_body(f"{name}", x=piece_x, y=piece_y, z=piece_z, rx=piece_rx, rz=piece_rz), on=frame
    )
    s3d.joint(f"{name}_spin", bracket_body_obj, frame, kind="continuous")
    return bracket_body_obj


def pivot_support_body():
    pivot_pin_1 = s3d.transform(pivot_pin("pivot_pin_1"), x=14.3, y=1.6, z=28.6, rx=46.03, ry=10.77, rz=10.97)
    pivot_pin_2 = s3d.transform(pivot_pin("pivot_pin_2"), x=-6.2, y=-12.9, z=14.1, rx=0, ry=0, rz=90)
    return s3d.group("pivot_support", pivot_pin_1, pivot_pin_2)


def bracket_body(name, x=0, y=-5, z=-13, rx=0, rz=0):
    angle_bracket_piece = s3d.transform(angle_bracket(f"{name}_piece"), x=x, y=y, z=z, rx=rx, rz=rz)
    return s3d.group(name, angle_bracket_piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 5.0, both=True), rx=90)


def angle_bracket(name, width=20, depth=30, height=30, hole_d=10):
    t = 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), t, both=True), z=-14)
    wall = s3d.at(s3d.extrude("wall", s3d.rect(width, t), height - t, both=True), y=14, z=1)
    s3d.join(base, wall)
    s3d.hole(base, hole_d, on=s3d.Frame((0, -5, -15)))
    s3d.hole(base, hole_d, on=s3d.Frame((0, 15, 5), normal=(0, -1, 0)))
    return base
