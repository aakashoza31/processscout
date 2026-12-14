import sand3d as s3d
import math


def folding_table():
    stationary_panel = stationary_panel_body()
    swinging_panel = panel(stationary_panel, "swinging_panel", x=214.26, y=119.01, z=33.75, rx=-90, ry=0.2, rz=90)
    return s3d.assembly("folding_table", stationary_panel, swinging_panel, swinging_panel=swinging_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_panel = s3d.at(swinging_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", swinging_panel, frame, kind="continuous")
    return swinging_panel


def stationary_panel_body():
    base_panel_piece = s3d.transform(block("base_panel_piece", 430, 318, 12), x=-0.49, y=0.01, z=6)
    hinge_bracket_piece = s3d.transform(hinge_bracket("hinge_bracket_piece"), x=202.26, y=107.01, z=27)
    return s3d.group("stationary_panel", base_panel_piece, hinge_bracket_piece)


def swinging_panel_body(name):
    folding_panel_piece = s3d.transform(
        block(f"{name}_folding_panel", 430, 291, 12), x=-132.5, y=-25.65, z=215, ry=90, rz=90
    )
    hinge_leaf_piece = s3d.transform(hinge_leaf(f"{name}_hinge_leaf"), x=-12, y=-9.33, z=-0.75, ry=90, rz=-90)
    return s3d.group(name, folding_panel_piece, hinge_leaf_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def hinge_leaf(name):
    profile = s3d.poly(
        [
            (-25, 20),
            (-22, 22.325),
            (22, 22.325),
            (25, 19.325),
            (25, -7),
            (22, -15),
            (15, -21),
            (8, -22.325),
            (1, -20),
            (-25, 10),
        ]
    )
    plate = s3d.transform(s3d.extrude(name, profile, 1.5, both=True), rx=90, rz=90)
    s3d.hole(plate, 5, on=s3d.Frame((0, 12, -9.33), normal=(1, 0, 0)))
    s3d.hole(
        plate,
        4,
        on=[s3d.Frame((0, 15, 16.32), normal=(1, 0, 0)), s3d.Frame((0, -19, 16.32), normal=(1, 0, 0))],
        csk=(7, 90),
    )
    return plate


def hinge_bracket(
    name,
    width=24,
    length=60,
    height=30,
    thickness=1.5,
    bend_radius=1,
    peak_radius=8.25,
    peak_y=12,
    bore_d=5,
    fixing_d=4,
    sink_d=7,
    pitch=15,
):
    bottom = -height / 2
    bend_x = width / 2 - thickness - bend_radius
    bend_z = bottom + thickness + bend_radius
    base = s3d.at(
        s3d.extrude(name, s3d.rect(bend_x + width / 2, length), thickness, both=True),
        x=(bend_x - width / 2) / 2,
        z=bottom + thickness / 2,
    )
    fixing_holes(base, fixing_d, sink_d, pitch, bottom + thickness, thickness)
    corner_profile = s3d.poly(
        [
            (bend_x, bottom),
            s3d.arc(center=(bend_x, bend_z), r=bend_radius + thickness, start=-90, end=0),
            (width / 2, bend_z),
            (width / 2 - thickness, bend_z),
            s3d.arc(center=(bend_x, bend_z), r=bend_radius, start=0, end=-90),
        ]
    )
    corner = s3d.at(s3d.extrude("bend", corner_profile, length, both=True), rx=90)
    peak_z = height / 2 - peak_radius
    left_angle = tangent_angle(-length / 2, bottom + thickness, peak_y, peak_z, peak_radius, -1)
    right_angle = tangent_angle(length / 2, bottom + thickness, peak_y, peak_z, peak_radius, 1)
    web_profile = s3d.poly(
        [
            (-length / 2, bottom + thickness),
            s3d.arc(center=(peak_y, peak_z), r=peak_radius, start=left_angle, end=right_angle),
            (length / 2, bottom + thickness),
        ]
    )
    web = s3d.extrude("web", web_profile, thickness, both=True)
    web = s3d.transform(web, rx=90, rz=90, x=width / 2 - thickness / 2)
    s3d.hole(web, bore_d, depth=thickness, on=s3d.Frame((width / 2, peak_y, peak_z), (1, 0, 0)))
    return s3d.join(base, corner, web)


def tangent_angle(y, z, cy, cz, radius, side):
    dy, dz = y - cy, z - cz
    return math.degrees(math.atan2(dz, dy) + side * math.acos(radius / math.hypot(dy, dz))) % 360


def fixing_holes(ob, diameter, sink, pitch, top, thickness):
    s3d.hole(ob, diameter, depth=thickness, csk=(sink, 90), on=s3d.grid(1, 4, 0, pitch, on=s3d.Frame((0, 0, top))))
