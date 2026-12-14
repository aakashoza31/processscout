import sand3d as s3d
import math


def part_a_assembly():
    part_a = part_a_body()
    hinged_panel = panel(part_a, "hinged_panel", x=463.87, y=160.82, z=320.87, rx=-100.54, ry=-25.97, rz=-149.75)
    return s3d.assembly("part_a_assembly", part_a, hinged_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_panel = s3d.at(hinged_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_panel, frame, kind="continuous")
    return hinged_panel


def part_a_body():
    triangular_panel_2 = s3d.transform(
        triangular_panel("triangular_panel_2"), x=-224, y=212.99, z=642.11, rx=-3.29, ry=-17.99, rz=-136.28
    )
    triangular_panel_3 = s3d.transform(
        triangular_panel("triangular_panel_3"), x=166.96, y=-475.08, z=487.44, rx=12.63, ry=25.03, rz=5.42
    )
    triangular_panel_4 = s3d.transform(
        triangular_panel("triangular_panel_4"), x=-254.82, y=-283.37, z=670.36, rx=-10.98, ry=8.73, rz=-68.62
    )
    triangular_panel_5 = s3d.transform(
        triangular_panel("triangular_panel_5"), x=459.56, y=-97.72, z=345.68, rx=35.22, ry=7.53, rz=78.92
    )
    return s3d.group("part_a_body", triangular_panel_2, triangular_panel_3, triangular_panel_4, triangular_panel_5)


def hinged_panel_body(name):
    hinged_panel_piece = s3d.transform(
        triangular_panel(f"{name}_piece"), x=169.21, y=-0.2, z=-272.68, rx=103.43, ry=58.36, rz=0
    )
    return s3d.group(name, hinged_panel_piece)


def triangular_panel(name, w=1164.95, h=865.8, t=38.1, rail=50.8, apex_x=-63.5, rise=88.9):
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2 + rise), (apex_x, h / 2)])
    panel = s3d.extrude(name, outline, t, both=True)
    return open_panel(panel, outline, rail, t)


def open_panel(panel, outline, rail, t):
    opening = s3d.extrude("opening", s3d.offset(outline, -rail), t * 2, both=True)
    return s3d.cut(panel, opening)
