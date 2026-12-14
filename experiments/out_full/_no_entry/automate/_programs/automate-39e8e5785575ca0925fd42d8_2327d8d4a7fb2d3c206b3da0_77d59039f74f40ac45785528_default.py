import sand3d as s3d


def rotating_plate_mount():
    fixed_support = fixed_support_body()
    rotating_plate = turntable(fixed_support, "rotating_plate", x=-109.31, y=87.6, z=37.03, ry=-90)
    return s3d.assembly("rotating_plate_mount", fixed_support, rotating_plate)


def turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_plate = s3d.at(rotating_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_plate, frame, kind="continuous")
    return rotating_plate


def fixed_support_body():
    mounting_block_piece = s3d.transform(
        mounting_block("mounting_block_piece"), x=-117.74, y=75.1, z=18.54, ry=90, rz=90
    )
    return s3d.group("fixed_support", mounting_block_piece)


def rotating_plate_body(name):
    piece = s3d.transform(slotted_plate(f"{name}_piece"), x=-12.5, y=-87.62, z=-117.76, ry=90)
    return s3d.group(name, piece)


def mounting_block(name):
    return s3d.extrude(name, s3d.rect(36.98, 16.87), 25.0, both=True)


def slotted_plate(
    name,
    w=235.53,
    d=175.25,
    t=25,
    left_depth=53.87,
    left_width=15,
    bottom_x=-55.77,
    bottom_width=25,
    bottom_depth=53.78,
    top_x=4.35,
    top_width=12,
    top_depth=50,
    right_depth=51.5,
    right_width=25,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    edge_notch(plate, -w / 2 + left_depth / 2, 0.02, left_depth, left_width)
    edge_notch(plate, bottom_x + bottom_width / 2, -d / 2 + bottom_depth / 2, bottom_width, bottom_depth)
    edge_notch(plate, top_x + top_width / 2, d / 2 - top_depth / 2, top_width, top_depth)
    edge_notch(plate, w / 2 - right_depth / 2, -7.4 - right_width / 2, right_depth, right_width)
    curved_relief(plate, d, t)
    return plate


def edge_notch(plate, x, y, width, length):
    s3d.pocket(plate, s3d.rect(width, length), on=plate.face("top").move(x=x, y=y))


def curved_relief(plate, depth, thickness):
    wall_right = s3d.spline(
        [
            (11.6, 6),
            (8, -2),
            (5.5, -10.9),
            (16, -24),
            (26.5, -39.7),
            (28.7, -54),
            (21.5, -69.5),
            (7.2, -84.3),
            (6.6, -depth / 2 - 1),
        ]
    )
    wall_left = s3d.spline(
        [
            (-18.8, -depth / 2 - 1),
            (-17.7, -78.8),
            (-10.5, -66.7),
            (3.3, -52.9),
            (-4.4, -41.4),
            (-16.6, -24.8),
            (-18.8, -13.8),
            (-18.8, -3.8),
            (-11.6, 16),
        ]
    )
    profile = s3d.poly([(-11.6, 16), (11.6, 6), wall_right, (-18.8, -depth / 2 - 1), wall_left])
    s3d.cut(plate, s3d.extrude("relief", profile, thickness + 2, both=True))
