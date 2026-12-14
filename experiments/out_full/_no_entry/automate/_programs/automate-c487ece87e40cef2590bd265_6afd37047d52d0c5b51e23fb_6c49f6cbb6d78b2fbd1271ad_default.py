import sand3d as s3d
import math


def tilting_display():
    panel_mount = panel_mount_body()
    bracket_carriage = bracket(panel_mount, "bracket_carriage", x=-2.7, y=-12.03, z=53.58, rx=90, ry=51)
    return s3d.assembly("tilting_display", panel_mount, bracket_carriage)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_carriage = s3d.at(bracket_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket_carriage, frame, kind="continuous")
    return bracket_carriage


def panel_mount_body():
    display_panel_piece = display_panel("panel_mount_piece")
    display_panel_piece = s3d.transform(display_panel_piece, x=264, y=8.92, z=620)
    return s3d.group("panel_mount", display_panel_piece)


def bracket_carriage_body(name):
    bracket_carriage_piece = support_bracket(f"{name}_piece")
    bracket_carriage_piece = s3d.transform(bracket_carriage_piece, x=-419.1, y=342.9, z=-6.35, rx=-90, ry=0, rz=-90)
    return s3d.group(name, bracket_carriage_piece)


def support_bracket(
    name,
    w=762,
    t=12.7,
    h=914.4,
    hole_d=19.05,
    leg=76.2,
    bevel=25.4,
    opening_run=228.6,
    opening_drop=279.4,
    corner_r=6.35,
):
    x = w / 2
    z = h / 2
    profile = s3d.poly(
        [
            (-x + bevel, -z),
            (-x + leg - bevel, -z),
            (-x + leg, -z + bevel),
            (-x + leg, -t),
            (hole_d, z - leg),
            (x - bevel, z - leg),
            (x, z - leg + bevel),
            (x, z - bevel),
            (x - bevel, z),
            (-x + bevel, z),
            (-x, z - bevel),
            (-x, -z + bevel),
        ]
    )
    plate = s3d.extrude(name, profile, t, both=True)
    plate = brace_opening(plate, -x + leg, z - leg, opening_run, opening_drop, corner_r)
    plate = mounting_holes(plate, w - leg, h - leg, hole_d)
    return s3d.at(plate, rx=90)


def brace_opening(plate, x, z, run, drop, radius):
    outline = s3d.poly([(x, z), (x, z - drop), (x + run, z)], fillet=radius)
    return s3d.pocket(plate, outline)


def mounting_holes(plate, px, py, diameter):
    s3d.hole(plate, diameter, on=s3d.grid(2, 1, px, on=s3d.local(plate, y=py / 2)))
    return s3d.hole(plate, diameter, on=s3d.local(plate, x=-px / 2, y=-py / 2))


def display_panel(name):
    return s3d.extrude(name, s3d.rect(609.6, 6.35), 1219.2, both=True)
