import sand3d as s3d


def folding_easel():
    seite_vorn = seite_vorn_body()
    panel_carriage = carriage(seite_vorn, "panel_carriage", x=-42.5, y=20.1, z=5, rx=-90, ry=73.55, rz=90)
    return s3d.assembly("folding_easel", seite_vorn, panel_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel_carriage = s3d.at(panel_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", panel_carriage, frame, kind="continuous")
    return panel_carriage


def seite_vorn_body():
    side_support_1 = s3d.transform(block("side_support_1_piece", 5, 45, 5), x=-40, y=-2.4, z=2.5)
    rear_crossbar = s3d.transform(block("rear_crossbar_piece", 75, 5, 5), x=0, y=-22.4, z=2.5)
    side_support_2 = s3d.transform(block("side_support_2_piece", 5, 45, 5), x=40, y=-2.4, z=2.5)
    front_crossbar_piece = s3d.transform(front_crossbar("front_crossbar_piece"), x=0, y=15.1, z=2.5)
    return s3d.group("seite_vorn_body", side_support_1, rear_crossbar, side_support_2, front_crossbar_piece)


def panel_carriage_body(name):
    piece = s3d.transform(display_panel(f"{name}_piece"), x=-22.5, y=-2.5, z=-42.5, ry=90, rz=-90)
    return s3d.group(name, piece)


def block(name, sx=5, sy=45, sz=5):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def front_crossbar(name, length=75, width=10, height=5):
    end_length = 22.5
    middle_length = length - 2 * end_length
    recess = 2
    end = s3d.extrude("end", s3d.rect(end_length, width), height)
    left = s3d.at(s3d.copy(end), x=-(length - end_length) / 2)
    right = s3d.at(s3d.copy(end), x=(length - end_length) / 2)
    middle = s3d.extrude("middle", s3d.rect(middle_length, width), height - recess)
    s3d.join(left, middle, right)
    return s3d.at(left, z=-2.5)


def display_panel(name, w=85, d=45, t=5, bore_d=36, bore_len=30, bore_y=15.75, bore_z=-18.5):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    cut_panel_bore(panel, bore_d, bore_len, bore_y, bore_z)
    return panel


def cut_panel_bore(panel, bore_d, bore_len, bore_y, bore_z):
    bore = s3d.at(s3d.cylinder("bore", bore_d, bore_len), y=bore_y, z=bore_z, ry=90)
    s3d.cut(panel, bore)
