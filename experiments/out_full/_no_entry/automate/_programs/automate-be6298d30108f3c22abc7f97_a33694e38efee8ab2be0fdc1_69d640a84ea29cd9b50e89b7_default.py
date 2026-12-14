import sand3d as s3d


def display_stand():
    part_d = part_d_body()
    swinging_panel = panel(part_d, "swinging_panel", x=-249.8, y=40.9, z=1100)
    return s3d.assembly("display_stand", part_d, swinging_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_panel = s3d.at(swinging_panel_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", swinging_panel, frame, kind="continuous")
    return swinging_panel


def part_d_body():
    side_rail_1 = s3d.transform(block("side_rail_1_piece", 40, 500, 40), x=410.2, y=330.9, z=580, rx=0, ry=0, rz=0)
    side_rail_2 = s3d.transform(block("side_rail_2_piece", 40, 500, 40), x=410.2, y=330.9, z=1080, rx=0, ry=0, rz=0)
    crossbar_1 = s3d.transform(block("crossbar_1_piece", 600, 40, 40), x=90.2, y=60.9, z=580, rx=0, ry=0, rz=0)
    leg_1 = s3d.transform(block("leg_1_piece", 40, 40, 1100), x=-229.8, y=600.9, z=550, rx=0, ry=0, rz=0)
    crossbar_2 = s3d.transform(block("crossbar_2_piece", 600, 40, 40), x=90.2, y=600.9, z=580, rx=0, ry=0, rz=0)
    shelf_piece = s3d.transform(shelf("shelf_piece"), x=90.2, y=330.9, z=612.5, rx=0, ry=0, rz=0)
    crossbar_3 = s3d.transform(block("crossbar_3_piece", 600, 40, 40), x=90.2, y=60.9, z=1080, rx=0, ry=0, rz=0)
    leg_2 = s3d.transform(block("leg_2_piece", 40, 40, 1100), x=410.2, y=600.9, z=550, rx=0, ry=0, rz=0)
    side_rail_3 = s3d.transform(block("side_rail_3_piece", 40, 500, 40), x=-229.8, y=330.9, z=1080, rx=0, ry=0, rz=0)
    leg_3 = s3d.transform(block("leg_3_piece", 40, 40, 1100), x=-229.8, y=60.9, z=550, rx=0, ry=0, rz=0)
    leg_4 = s3d.transform(block("leg_4_piece", 40, 40, 1100), x=410.2, y=60.9, z=550, rx=0, ry=0, rz=0)
    side_rail_4 = s3d.transform(block("side_rail_4_piece", 40, 500, 40), x=-229.8, y=330.9, z=580, rx=0, ry=0, rz=0)
    crossbar_4 = s3d.transform(block("crossbar_4_piece", 600, 40, 40), x=90.2, y=600.9, z=1080, rx=0, ry=0, rz=0)
    return s3d.group(
        "part_d_body",
        side_rail_1,
        side_rail_2,
        crossbar_1,
        leg_1,
        crossbar_2,
        shelf_piece,
        crossbar_3,
        leg_2,
        side_rail_3,
        leg_3,
        leg_4,
        side_rail_4,
        crossbar_4,
    )


def swinging_panel_body(name):
    piece = s3d.transform(part_e(f"{name}_piece"), x=-90.18, y=-328.06, z=-270, rx=0, ry=0, rz=76.74)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def shelf(name, w=680, d=580, t=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch_w = w / 17
    notch_d = d / 14.5
    tool = s3d.extrude("corner notch", s3d.rect(notch_w, notch_d), t, both=True)
    corners = s3d.grid(2, 2, w - notch_w, d - notch_d)
    s3d.cut(plate, s3d.at(tool, on=corners))
    return plate


def part_e(name, w=680, d=25, h=540, rail=40):
    frame = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * rail, h - 2 * rail), d, both=True)
    frame = s3d.cut(frame, opening)
    return s3d.at(frame, rx=90)
