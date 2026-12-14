import sand3d as s3d


def birdhouse():
    birdhouse_shell = birdhouse_shell_body()
    roof_carriage = roof(birdhouse_shell, "roof_carriage", x=12.47, y=-167.53, z=319.98)
    return s3d.assembly("birdhouse", birdhouse_shell, roof_carriage)


def roof(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roof_carriage = s3d.at(roof_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", roof_carriage, frame, kind="prismatic", range=(-290, 0))
    return roof_carriage


def birdhouse_shell_body():
    entry_panel_1 = s3d.transform(entry_panel("entry_panel_1"), x=-0.03, y=182.47, z=269.98)
    corner_post_1 = s3d.transform(block("corner_post_1", 40, 15, 275), x=-140.03, y=167.47, z=152.48)
    cross_brace_1 = s3d.transform(block("cross_brace_1", 100, 350, 15), x=-0.03, y=-0.03, z=7.48)
    front_wall_board_1 = s3d.transform(block("front_wall_board_1", 320, 15, 100), x=-0.03, y=-182.53, z=159.98)
    side_wall_board_1 = s3d.transform(block("side_wall_board_1", 15, 380, 100), x=167.47, y=-0.03, z=49.98)
    front_wall_board_2 = s3d.transform(block("front_wall_board_2", 320, 15, 100), x=-0.03, y=-182.53, z=49.98)
    corner_post_2 = s3d.transform(block("corner_post_2", 40, 15, 275), x=139.97, y=167.47, z=152.48)
    cross_brace_2 = s3d.transform(block("cross_brace_2", 100, 350, 15), x=109.97, y=-0.03, z=7.48)
    corner_post_3 = s3d.transform(block("corner_post_3", 40, 15, 275), x=139.97, y=-167.53, z=152.48)
    front_wall_board_3 = s3d.transform(block("front_wall_board_3", 320, 15, 100), x=-0.03, y=182.47, z=159.98)
    side_wall_board_2 = s3d.transform(block("side_wall_board_2", 15, 380, 100), x=-167.53, y=-0.03, z=269.98)
    cross_brace_3 = s3d.transform(block("cross_brace_3", 100, 350, 15), x=-110.03, y=-0.03, z=7.48)
    corner_post_4 = s3d.transform(block("corner_post_4", 40, 15, 275), x=-140.03, y=-167.53, z=152.48)
    side_wall_board_3 = s3d.transform(block("side_wall_board_3", 15, 380, 100), x=167.47, y=-0.03, z=269.98)
    side_wall_board_4 = s3d.transform(block("side_wall_board_4", 15, 380, 100), x=-167.53, y=-0.03, z=49.98)
    entry_panel_2 = s3d.transform(entry_panel("entry_panel_2"), x=-0.03, y=-182.53, z=269.98)
    front_wall_board_4 = s3d.transform(block("front_wall_board_4", 320, 15, 100), x=-0.03, y=182.47, z=49.98)
    side_wall_board_5 = s3d.transform(block("side_wall_board_5", 15, 380, 100), x=167.47, y=-0.03, z=159.98)
    side_wall_board_6 = s3d.transform(block("side_wall_board_6", 15, 380, 100), x=-167.53, y=-0.03, z=159.98)
    return s3d.group(
        "birdhouse_shell",
        entry_panel_1,
        corner_post_1,
        cross_brace_1,
        front_wall_board_1,
        side_wall_board_1,
        front_wall_board_2,
        corner_post_2,
        cross_brace_2,
        corner_post_3,
        front_wall_board_3,
        side_wall_board_2,
        cross_brace_3,
        corner_post_4,
        side_wall_board_3,
        side_wall_board_4,
        entry_panel_2,
        front_wall_board_4,
        side_wall_board_5,
        side_wall_board_6,
    )


def roof_carriage_body(name):
    piece = s3d.transform(sliding_roof(f"{name}_piece"), x=0, y=167.5, z=-15)
    return s3d.group(name, piece)


def entry_panel(name, width=320, depth=15, height=100):
    plate = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    arch = s3d.extrude("arch cutter", s3d.ellipse(width * 0.38, height * 0.98), depth * 2, both=True)
    arch = s3d.at(arch, rx=90, z=-height / 2)
    lower = s3d.at(s3d.box("lower cutter", width * 0.38, depth * 2, height), z=-height)
    s3d.cut(plate, arch, lower)
    return plate


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def sliding_roof(name, w=320, d=350, h=30, gap=10, rib_w=15):
    board_w = (w - 2 * gap) / 3
    thickness = h / 2
    boards = s3d.at(s3d.box(name, board_w, d, thickness), on=s3d.grid(3, 1, board_w + gap))
    base = s3d.join(*boards)
    add_ribs(base, w, rib_w, thickness, 3, d / 4)
    add_ribs(base, w, rib_w, thickness, 2, d - rib_w)
    return base


def add_ribs(base, width, rib_width, thickness, count, pitch):
    ribs = s3d.at(s3d.box("rib", width, rib_width, thickness), on=s3d.grid(1, count, 0, pitch), z=-thickness)
    return s3d.join(base, ribs)
