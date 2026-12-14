import sand3d as s3d


def storage_cabinet():
    cabinet_shell = cabinet_shell_body()
    swinging_side = door(cabinet_shell, "swinging_side", x=440.04, y=273.65, z=402.97, rz=69.56)
    folding_side = door(swinging_side, "folding_side", x=-280, y=-19, piece_rz=24.55, piece_x=-131.29, piece_y=-49.53)
    return s3d.assembly("storage_cabinet", cabinet_shell, swinging_side, folding_side)


def door(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-140, piece_y=-9.5, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    side = s3d.at(side_body(f"{name}", x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", side, frame, kind="continuous")
    return side


def cabinet_shell_body():
    cabinet_panel_piece = s3d.transform(block("cabinet_panel_piece", 800, 19, 800), x=40.04, y=283.12, z=402.97)
    cabinet_side_panel_1 = s3d.transform(
        cabinet_side_panel("cabinet_side_panel_1"), x=-399.95, y=139.09, z=402.97, rz=77.33
    )
    cabinet_edge_rail_1 = s3d.transform(cabinet_edge_rail("cabinet_edge_rail_1"), x=-431.3, y=-283.55, z=401.47, ry=-90)
    cabinet_edge_rail_2 = s3d.transform(cabinet_edge_rail("cabinet_edge_rail_2"), x=-38.8, y=-285.03, z=795.47)
    cabinet_edge_rail_3 = s3d.transform(cabinet_edge_rail("cabinet_edge_rail_3"), x=353.7, y=-283.5, z=401.47, ry=90)
    cabinet_edge_rail_4 = s3d.transform(cabinet_edge_rail("cabinet_edge_rail_4"), x=-38.8, y=-285.03, z=7.47, rx=90)
    cabinet_side_panel_4 = s3d.transform(
        cabinet_side_panel("cabinet_side_panel_4"), x=-439.37, y=-135.73, z=402.97, rz=86.35
    )
    return s3d.group(
        "cabinet_shell",
        cabinet_panel_piece,
        cabinet_side_panel_1,
        cabinet_edge_rail_1,
        cabinet_edge_rail_2,
        cabinet_edge_rail_3,
        cabinet_edge_rail_4,
        cabinet_side_panel_4,
    )


def side_body(name, x=-140, y=-9.5, rz=0):
    piece = s3d.transform(cabinet_side_panel(f"{name}_piece"), x=x, y=y, rz=rz)
    return s3d.group(name, piece)


def block(name, sx=800, sy=19, sz=800):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def cabinet_side_panel(name, sx=280, sy=19, sz=800):
    return block(name, sx, sy, sz)


def cabinet_edge_rail(name, length=800, width=15, height=15, thickness=1.5):
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-width / 2 + thickness, -height / 2),
            (-width / 2 + thickness, height / 2 - thickness),
            (width / 2, height / 2 - thickness),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.transform(s3d.at(rail, ry=90), mirror="y")
