import math
import sand3d as s3d


def rotating_corner_shelf():
    part_c = part_c_body()
    rotating_shelf_carriage = shelf_turntable(
        part_c, "rotating_shelf_carriage", y=-247.45, z=16.01, rx=90, ry=-25, rz=90
    )
    return s3d.assembly("rotating_corner_shelf", part_c, rotating_shelf_carriage)


def shelf_turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shelf_carriage = s3d.at(rotating_shelf_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_shelf_carriage, frame, kind="continuous")
    return rotating_shelf_carriage


def part_c_body():
    curved_side_panel_1 = s3d.transform(curved_side_panel("curved_side_panel_1"), x=307.5, y=2.55, z=258.01)
    shelf_base = s3d.transform(block("shelf_base", 610, 500, 16), x=0, y=2.55, z=8.01)
    curved_side_panel_2 = s3d.transform(curved_side_panel("curved_side_panel_2"), x=-307.5, y=2.55, z=258.01)
    return s3d.group("part_c_body", curved_side_panel_1, shelf_base, curved_side_panel_2)


def rotating_shelf_carriage_body(name):
    rotating_shelf_carriage_piece = s3d.transform(
        block(f"{name}_piece", 595, 500, 12), x=250, y=6, z=0, rx=0, ry=90, rz=90
    )
    return s3d.group(name, rotating_shelf_carriage_piece)


def curved_side_panel(name, thickness=5, width=500, height=516, slot_outer=460, slot_inner=450, slot_angle=70):
    foot = height - width
    outline = s3d.poly(
        [
            (0, -foot),
            (width, -foot),
            (width, 0),
            s3d.arc(center=(0, 0), r=width, start=0, end=90),
            (0, -foot),
        ]
    )
    panel = s3d.extrude(name, outline, thickness, both=True)
    panel = curved_slot(panel, slot_inner, slot_outer, slot_angle)
    return s3d.at(panel, rx=90, rz=90, y=-width / 2, z=foot - height / 2)


def curved_slot(panel, inner, outer, angle):
    path = s3d.arc(center=(0, 0), r=(inner + outer) / 2, start=(90 - angle) / 2, end=(90 + angle) / 2)
    return s3d.pocket(panel, s3d.stroke(path, outer - inner))


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
