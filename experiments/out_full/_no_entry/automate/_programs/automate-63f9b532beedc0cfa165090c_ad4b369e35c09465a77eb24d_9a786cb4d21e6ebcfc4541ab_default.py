import math
import sand3d as s3d


def storage_cabinet():
    cabinet_carcass = cabinet_carcass_body()
    door = door_leaf(cabinet_carcass, "door", x=125, y=174.2, z=109)
    return s3d.assembly("storage_cabinet", cabinet_carcass, door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door = s3d.at(door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", door, frame, kind="continuous")
    return door


def cabinet_carcass_body():
    back_panel_piece = s3d.transform(
        block("back_panel_piece", sx=250, sy=9, sz=320), x=0, y=-151.3, z=169, rx=0, ry=0, rz=0
    )
    side_panel_1 = s3d.transform(side_panel("side_panel_1"), x=-129.5, y=9.2, z=209, rx=0, ry=0, rz=0)
    side_panel_2 = s3d.transform(side_panel("side_panel_2"), x=129.5, y=9.2, z=209, rx=0, ry=0, rz=0)
    cross_rail_1 = s3d.transform(block("cross_rail_1", sx=250, sy=9, sz=30), x=0, y=-151.3, z=394, rx=0, ry=0, rz=0)
    lower_apron_piece = s3d.transform(
        block("lower_apron_piece", sx=250, sy=9, sz=100), x=0, y=169.7, z=59, rx=0, ry=0, rz=0
    )
    cross_rail_2 = s3d.transform(block("cross_rail_2", sx=250, sy=9, sz=30), x=0, y=169.7, z=369, rx=0, ry=0, rz=0)
    cabinet_base_piece = s3d.transform(
        block("cabinet_base_piece", sx=268, sy=330, sz=9), x=0, y=9.2, z=4.5, rx=0, ry=0, rz=0
    )
    cabinet_top_piece = s3d.transform(
        block("cabinet_top_piece", sx=268, sy=350, sz=9), x=0, y=0.04, z=401.71, rx=-4.33, ry=0, rz=0
    )
    return s3d.group(
        "cabinet_carcass",
        back_panel_piece,
        side_panel_1,
        side_panel_2,
        cross_rail_1,
        lower_apron_piece,
        cross_rail_2,
        cabinet_base_piece,
        cabinet_top_piece,
    )


def door_body(name):
    door_piece = s3d.transform(block(f"{name}_piece", sx=250, sy=9, sz=245), x=-125, y=-4.5, z=122.5, rx=0, ry=0, rz=0)
    return s3d.group(name, door_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def side_panel(name, thickness=9, width=330, height=400):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    half_w = width / 2
    half_h = height / 2
    rise = width * 0.08
    top_mid = half_h - rise / 2
    edge_l = -top_mid + rise / 2
    edge_r = -top_mid - rise / 2
    profile = s3d.poly([(-half_h - 20, -half_w), (edge_l, -half_w), (edge_r, half_w), (-half_h - 20, half_w)])
    tool = s3d.extrude("slope_tool", profile, thickness + 2, both=True)
    tool = s3d.at(tool, ry=90)
    s3d.cut(panel, tool)
    return panel
