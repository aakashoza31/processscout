import sand3d as s3d


def garden_shed():
    shed_structure = shed_structure_body()
    door_leaf = leaf(shed_structure, "door_leaf", x=3000.02, y=-2300.01, z=1200.02)
    return s3d.assembly("garden_shed", shed_structure, door_leaf, door_leaf=door_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door_leaf = s3d.at(door_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", door_leaf, frame, kind="prismatic", range=(0, 600))
    s3d.joint(f"{name}_spin", door_leaf, frame, kind="continuous")
    return door_leaf


def shed_structure_body():
    shed_shell_piece = shed_shell("shed_structure_shed_shell")
    shed_shell_piece = s3d.transform(shed_shell_piece, x=0.02, y=-0.01, z=1500.02)
    window_panel_1 = s3d.transform(
        block("shed_structure_window_panel_1", sx=1000, sy=20, sz=1000), x=2000.02, y=-2400.01, z=1500.02
    )
    window_panel_2 = s3d.transform(
        block("shed_structure_window_panel_2", sx=1000, sy=20, sz=1000), x=-5899.98, y=1499.99, z=1500.02, rz=90
    )
    window_panel_3 = s3d.transform(
        block("shed_structure_window_panel_3", sx=1000, sy=20, sz=1000), x=-5899.98, y=99.99, z=1500.02, rz=90
    )
    window_panel_4 = s3d.transform(
        block("shed_structure_window_panel_4", sx=1000, sy=20, sz=1000), x=-5899.98, y=-1300.01, z=1500.02, rz=90
    )
    window_panel_5 = s3d.transform(
        block("shed_structure_window_panel_5", sx=1000, sy=20, sz=1000), x=-799.98, y=-2400.01, z=1500.02
    )
    window_panel_6 = s3d.transform(
        block("shed_structure_window_panel_6", sx=1000, sy=20, sz=1000), x=-2199.98, y=-2400.01, z=1500.02
    )
    window_panel_7 = s3d.transform(
        block("shed_structure_window_panel_7", sx=1000, sy=20, sz=1000), x=-3599.98, y=-2400.01, z=1500.02
    )
    shed_floor_piece = s3d.transform(
        block("shed_structure_shed_floor", sx=12000, sy=5000, sz=20), x=0.02, y=-0.01, z=10.02
    )
    window_panel_8 = s3d.transform(
        block("shed_structure_window_panel_8", sx=1000, sy=20, sz=1000), x=2000.02, y=-2400.01, z=1500.02
    )
    window_panel_9 = s3d.transform(
        block("shed_structure_window_panel_9", sx=1000, sy=20, sz=1000), x=600.02, y=-2400.01, z=1500.02
    )
    return s3d.group(
        "shed_structure",
        shed_shell_piece,
        window_panel_1,
        window_panel_2,
        window_panel_3,
        window_panel_4,
        window_panel_5,
        window_panel_6,
        window_panel_7,
        shed_floor_piece,
        window_panel_8,
        window_panel_9,
    )


def door_leaf_body(name):
    door_leaf_piece = entry_door(f"{name}_piece")
    door_leaf_piece = s3d.transform(door_leaf_piece, x=50, y=500, z=0, rz=90)
    return s3d.group(name, door_leaf_piece)


def shed_shell(name, length=12000, width=5000, height=3000, wall=200):
    half_l = length / 2
    half_w = width / 2
    shell = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    inner = s3d.extrude("inside", s3d.rect(length - 2 * wall, width - 2 * wall), height + 2, both=True)
    shell = s3d.cut(shell, inner)
    window = s3d.box("window", 900, wall + 2, 1400)
    long_frames = s3d.grid(7, 1, 1400).move(y=-half_w + wall / 2)
    windows = s3d.at(window, on=long_frames)
    shell = s3d.cut(shell, *windows)
    end_window = s3d.box("end_window", wall + 2, 700, 1000)
    end_frames = s3d.grid(1, 2, 0, 1100).move(x=half_l - wall / 2)
    ends = s3d.at(end_window, on=end_frames)
    shell = s3d.cut(shell, *ends)
    return shell


def block(name, sx=1000, sy=20, sz=1000):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def entry_door(name, sx=1000, sy=100, sz=2400):
    return block(name, sx, sy, sz)
