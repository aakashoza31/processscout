import sand3d as s3d


def storage_tray():
    tray_structure = tray_structure_body()
    sliding_post = adjustable_post(tray_structure, "sliding_post", x=-647.57, y=861.36, ry=90)
    return s3d.assembly("storage_tray", tray_structure, sliding_post)


def adjustable_post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_post = s3d.at(sliding_post_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_post, frame, kind="prismatic", range=(-203.3, 1409.6))
    return sliding_post


def tray_structure_body():
    board_piece = s3d.transform(board("board_piece"), x=0, y=10.46, z=381, rx=0, ry=0, rz=0)
    support_block_piece = s3d.transform(
        block("support_block_piece", 254, 254, 368.3), x=297.18, y=-673.27, z=184.15, rx=0, ry=0, rz=0
    )
    part_c_piece = s3d.transform(part_c("part_c_piece"), x=0, y=23.16, z=279.4, rx=0, ry=0, rz=0)
    upright_post_2_piece = s3d.transform(
        block("upright_post_2_piece", 88.9, 38.1, 368.3), x=781.05, y=226.36, z=184.15, rx=0, ry=0, rz=0
    )
    brace_block_piece = s3d.transform(
        block("brace_block_piece", 381, 660.4, 368.3), x=-445.31, y=-518.57, z=184.15, rx=0, ry=0, rz=45
    )
    upright_post_3_piece = s3d.transform(
        block("upright_post_3_piece", 88.9, 38.1, 368.3), x=-781.05, y=226.36, z=184.15, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "tray_structure",
        board_piece,
        support_block_piece,
        part_c_piece,
        upright_post_2_piece,
        brace_block_piece,
        upright_post_3_piece,
    )


def sliding_post_body(name):
    sliding_post_piece = s3d.transform(
        block(f"{name}_piece", 88.9, 38.1, 368.3), x=-184.15, y=-19.05, z=44.45, rx=0, ry=90, rz=0
    )
    return s3d.group(name, sliding_post_piece)


def board(name, w=1651, d=1701.8, t=25.4):
    pts = [
        (-0.39 * w, d / 2),
        (0.05 * w, d / 2),
        (w / 2, 0.23 * d),
        (w / 2, -0.43 * d),
        (0.46 * w, -0.43 * d),
        (0.46 * w, -d / 2),
        (0.12 * w, -d / 2),
        (-w / 2, 0.12 * d),
        (-w / 2, 0.40 * d),
    ]
    return s3d.extrude(name, s3d.poly(pts), t, both=True)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def part_c(name, w=1701.8, d=1727.2, h=558.8, t=25.4, rim=88.9, end=114.3):
    side = stepped_side("side", w, d, h, t, rim, end)
    other = s3d.transform(s3d.copy(side), mirror="x")
    back = s3d.at(s3d.extrude(name, s3d.rect(w - 2 * (rim - t), t), h, both=True), y=d / 2 - t / 2)
    cap = s3d.at(s3d.extrude("back_rim", s3d.rect(w - 2 * (rim - t), end), t), y=d / 2 - end / 2, z=h / 2 - t)
    return s3d.join(back, side, other, cap)


def stepped_side(name, w, d, h, t, rim, end):
    x = w / 2
    y = d / 2
    profile = s3d.poly(
        [
            (x - rim, -y),
            (x - rim + t, -y),
            (x - rim + t, -y + end - t),
            (x, -y + end - t),
            (x, y - end),
            (x - rim + t, y - end),
            (x - rim + t, y),
            (x - rim, y),
            (x - rim, y - end - t),
            (x - t, y - end - t),
            (x - t, -y + end),
            (x - rim, -y + end),
        ]
    )
    wall = s3d.extrude(name, profile, h, both=True)
    cap = s3d.at(
        s3d.extrude("side_rim", s3d.rect(rim, d - 2 * end + t), t),
        x=x - rim / 2,
        y=-t / 2,
        z=h / 2 - t,
    )
    return s3d.join(wall, cap)
