import math
import sand3d as s3d


def dodecahedron():
    core_panels = core_panels_body()
    main_carriage = moving_panel(
        core_panels, "main_carriage", x=-28.23, y=6.36, z=34.28, rx=90, ry=63.44, rz=-18, range=(-20.5, 0)
    )
    upper_left_panel = shell_panel(
        main_carriage, "upper_left_panel", x=-55.39, y=-12.7, z=20.55, rx=-33.02, ry=15.24, rz=-67.98
    )
    upper_right_panel = moving_panel(
        main_carriage,
        "upper_right_panel",
        x=-49.04,
        z=-15.94,
        rx=-33.02,
        ry=15.24,
        rz=112.02,
        piece_rx=90,
        piece_x=23.77,
        piece_y=6.35,
        piece_z=-2.43,
    )
    lower_left_panel = moving_panel(
        main_carriage,
        "lower_left_panel",
        x=-18.73,
        z=25.78,
        rx=-109.96,
        ry=25.17,
        rz=-98.78,
        piece_rx=0,
        piece_ry=-90,
        piece_rz=-90,
        piece_x=-31.24,
        piece_z=0,
        range=(-12.7, 17.6),
    )
    lower_right_panel = moving_panel(
        main_carriage,
        "lower_right_panel",
        x=-18.73,
        z=-25.78,
        ry=72,
        piece_ry=-54,
        piece_rz=63.43,
        piece_x=16.31,
        piece_y=18.42,
    )
    outer_left_panel = moving_panel(
        upper_left_panel,
        "outer_left_panel",
        x=-63.24,
        z=-20.55,
        rx=-33.02,
        ry=15.24,
        rz=112.02,
        piece_rx=90,
        piece_ry=-18,
        piece_x=36.24,
        piece_z=-3.92,
        range=(0, 7.8),
    )
    inner_left_panel = shell_panel(
        lower_left_panel, "inner_left_panel", x=-55.39, y=-12.7, z=20.55, rx=-33.02, ry=15.24, rz=-67.98
    )
    lower_inner_panel = shell_panel(
        lower_left_panel,
        "lower_inner_panel",
        x=-55.39,
        y=-12.7,
        z=-20.55,
        rx=33.02,
        ry=-15.24,
        rz=-67.98,
        piece_rx=0,
        piece_ry=-90,
        piece_rz=-90,
        piece_x=-39.09,
        piece_z=0,
    )
    outer_right_panel = shell_panel(
        lower_right_panel,
        "outer_right_panel",
        x=38.19,
        y=47.99,
        z=-14.21,
        rx=146.98,
        ry=-15.24,
        rz=-48.59,
        piece_rx=90,
        piece_rz=180,
    )
    upper_inner_panel = shell_panel(
        inner_left_panel,
        "upper_inner_panel",
        x=-58.63,
        z=-26.89,
        rx=33.02,
        ry=-15.24,
        rz=-67.98,
        piece_rx=90,
        piece_rz=180,
    )
    return s3d.assembly(
        "dodecahedron",
        core_panels,
        main_carriage,
        upper_left_panel,
        upper_right_panel,
        lower_left_panel,
        lower_right_panel,
        outer_left_panel,
        inner_left_panel,
        lower_inner_panel,
        outer_right_panel,
        upper_inner_panel,
    )


def moving_panel(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=-23.77,
    piece_y=-6.35,
    piece_z=2.43,
    piece_rx=-90,
    piece_ry=54,
    piece_rz=0,
    range=(-11.2, 11.2),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(
        pentagonal_panel_body(name, x=piece_x, y=piece_y, z=piece_z, rx=piece_rx, ry=piece_ry, rz=piece_rz), on=frame
    )
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def shell_panel(
    parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-36.24, piece_z=3.92, piece_rx=-90, piece_ry=-18, piece_rz=0
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pentagonal_panel_body(name, x=piece_x, z=piece_z, rx=piece_rx, ry=piece_ry, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def core_panels_body():
    panel_4 = s3d.transform(
        pentagonal_panel("pentagonal_panel_4"), x=42.02, y=8.31, z=56.83, rx=-31.72, ry=-58.28, rz=54
    )
    panel_5 = s3d.transform(pentagonal_panel("pentagonal_panel_5"), x=-2.45, y=-6.14, z=27.93)
    return s3d.group("core_panels", panel_4, panel_5)


def pentagonal_panel_body(name, x=-36.24, y=6.35, z=3.92, rx=-90, ry=-18, rz=0):
    piece = s3d.transform(pentagonal_panel(f"{name}_piece"), x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def pentagonal_panel(name, w=82.2, d=78.17, h=12.7, draft=32):
    radius = w / (2 * math.cos(math.radians(18)))
    panel = s3d.extrude(name, s3d.polygon(5, 2 * radius), h, taper=draft)
    return s3d.at(panel, rz=270, y=radius - d / 2, z=-h / 2)
