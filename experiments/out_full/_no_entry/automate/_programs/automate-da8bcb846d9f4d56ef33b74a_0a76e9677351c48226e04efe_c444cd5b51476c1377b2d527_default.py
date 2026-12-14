import math
import sand3d as s3d


def modular_board():
    base_panel = base_panel_body()
    outer_panel = panel(base_panel, "outer_panel", x=-120.64, y=-120.66, z=9.63)
    middle_panel = panel_pair(outer_panel, "middle_panel", x=120.65, y=120.65, z=1.66, rx=180, rz=90)
    end_panel = panel_pair(
        middle_panel,
        "end_panel",
        x=120.65,
        y=120.65,
        z=1.66,
        rz=90,
        piece_rz=0,
        piece_x=-120.65,
        piece_y=60.33,
        piece_z=-0.83,
    )
    return s3d.assembly("modular_board", base_panel, outer_panel, middle_panel, end_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(panel_body(name, rx=0), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-2.1, 2.1))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def panel_pair(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=0, piece_y=60.32, piece_z=0.83, piece_rz=180):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(panel_body(name, x=piece_x, y=piece_y, z=piece_z, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-2.1, 2.1))
    return body


def base_panel_body():
    piece = s3d.transform(studded_panel("studded_panel_1"), x=-60.32, y=0, z=10.46, rz=90)
    return s3d.group("base_panel", piece)


def panel_body(name, x=120.65, y=60.33, z=0.83, rx=180, rz=180):
    piece = s3d.transform(studded_panel(f"{name}_piece"), x=x, y=y, z=z, rx=rx, rz=rz)
    return s3d.group(name, piece)


def studded_panel(
    name,
    w=241.3,
    d=120.65,
    t=19.21,
    step=9.525,
    tab=38.1,
    pitch=12.065,
    ball=12.06,
    large_ball=12.7,
    large_pitch=13.335,
    dish_z=11.79,
    row_y=21.56,
):
    bottom = -10.43
    outline = s3d.poly([(-w / 2, d / 2), (w / 2, d / 2), (0, -d / 2)])
    base = s3d.at(s3d.extrude(name, outline, t), z=bottom)
    tab_profile = s3d.rect(tab * 2, tab)
    lug = s3d.at(s3d.extrude("tab", tab_profile, step), x=-d / 2 - large_pitch, y=-large_pitch, z=bottom, rz=-45)
    base = s3d.join(base, lug)
    tool = s3d.at(s3d.extrude("recess", tab_profile, t - step), x=d / 2 - large_pitch, y=large_pitch, z=bottom, rz=45)
    base = s3d.cut(base, tool)
    base = dimples(base, ball, dish_z, s3d.grid(19, 1, pitch).move(y=d / 2 - pitch))
    base = dimples(base, ball, dish_z, s3d.grid(3, 1, large_pitch).move(x=-d / 2, y=row_y))
    base = dimples(base, ball, dish_z, s3d.grid(1, 2, 0, large_pitch * 2).move(x=-d / 2, y=row_y))
    base = dimples(base, large_ball, dish_z, s3d.grid(3, 1, large_pitch).move(x=-pitch, y=row_y))
    base = dimples(base, large_ball, dish_z, s3d.grid(1).move(x=-pitch, y=row_y - large_pitch))
    return base


def dimples(ob, diameter, height, frames):
    cutter = s3d.at(s3d.sphere("spherical_dimple", diameter), z=height - diameter / 2)
    return s3d.cut(ob, s3d.at(cutter, on=frames))
