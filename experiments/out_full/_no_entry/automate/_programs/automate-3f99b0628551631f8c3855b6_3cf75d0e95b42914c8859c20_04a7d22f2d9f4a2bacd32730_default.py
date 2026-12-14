import sand3d as s3d
import math


def sliding_lid_box():
    enclosure = enclosure_body()
    lid_carriage = carriage(enclosure, "lid_carriage", x=250.83, y=110.33, z=248.4)
    return s3d.assembly("sliding_lid_box", enclosure, lid_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_carriage = s3d.at(lid_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", lid_carriage, frame, kind="prismatic", range=(-663.7, 0))
    return lid_carriage


def enclosure_body():
    side_panel_1 = s3d.transform(block("side_panel_1", 496.89, 15.08, 496.89), x=2.39, y=-102.79, z=248.4)
    front_panel_1 = s3d.transform(front_panel("front_panel"), x=-236.93, y=0, z=238.87)
    base_panel_1 = s3d.transform(block("base_panel", 463.55, 190.5, 15.08), x=2.39, y=0, z=7.5)
    side_panel_2 = s3d.transform(block("side_panel_2", 496.89, 15.08, 496.89), x=2.39, y=102.79, z=248.4)
    rear_panel_1 = s3d.transform(block("rear_panel", 15.08, 190.5, 477.84), x=241.7, y=0, z=238.87)
    return s3d.group("enclosure", side_panel_1, front_panel_1, base_panel_1, side_panel_2, rear_panel_1)


def lid_carriage_body(name):
    lid_end_rail_1 = s3d.transform(block(f"{name}_lid_end_rail_1", 15.08, 220.66, 31.75), x=7.54, y=-110.33, z=431.17)
    lid_side_rail_1 = s3d.transform(
        block(f"{name}_lid_side_rail_1", 531.81, 15.08, 31.75), x=-250.82, y=-228.2, z=431.17
    )
    sliding_lid_1 = s3d.transform(block(f"{name}_sliding_lid", 531.81, 250.83, 15.08), x=-250.82, y=-110.33, z=454.58)
    lid_side_rail_2 = s3d.transform(block(f"{name}_lid_side_rail_2", 531.81, 15.08, 31.75), x=-250.82, y=7.54, z=431.17)
    lid_end_rail_2 = s3d.transform(
        block(f"{name}_lid_end_rail_2", 15.08, 220.66, 31.75), x=-509.19, y=-110.33, z=431.17
    )
    return s3d.group(name, lid_end_rail_1, lid_side_rail_1, sliding_lid_1, lid_side_rail_2, lid_end_rail_2)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def front_panel(name, w=15.08, d=190.5, h=477.84):
    panel = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = panel_slot(w, d, h)
    return s3d.cut(panel, opening)


def panel_slot(w, d, h):
    span = d * 0.4
    height = h * (12.7 / 477.84)
    centre_z = -h * (105.57 / 477.84)
    tool = s3d.extrude("slot", s3d.rect(height, span), w * 2, both=True)
    return s3d.at(tool, ry=90, z=centre_z)
