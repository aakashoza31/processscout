import sand3d as s3d


def drill_press():
    stand = stand_body()
    head_carriage = carriage(stand, "head_carriage", x=-0.12, y=130.21, z=261.59)
    return s3d.assembly("drill_press", stand, head_carriage, head_carriage=head_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    head_carriage = s3d.at(head_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", head_carriage, frame, kind="prismatic", range=(-58.4, 475))
    s3d.joint(f"{name}_spin", head_carriage, frame, kind="continuous")
    return head_carriage


def stand_body():
    column_piece = s3d.transform(column("stand_column"), x=-0.12, y=130.21, z=457.17)
    base_plate_piece = s3d.transform(base_plate("stand_base_plate"), x=-0.01, y=-79.34, z=76.17, rz=0.03)
    return s3d.group("stand", column_piece, base_plate_piece)


def head_carriage_body(name):
    drill_head_piece = s3d.transform(drill_head(f"{name}_drill_head"), x=0, y=190.5, z=-12.7, rz=180)
    handle_knob_piece = s3d.transform(handle_knob(f"{name}_handle_knob"), x=0, y=0, z=-25.4)
    return s3d.group(name, drill_head_piece, handle_knob_piece)


def drill_head(name, w=393.7, d=330.2, h=381):
    rear_depth = 152.4
    front_depth = 127.0
    tab_depth = 50.8
    rear = s3d.at(s3d.extrude("rear", s3d.rect(w, rear_depth), h, both=True), y=-88.9)
    front = s3d.at(s3d.extrude("front", s3d.rect(w, front_depth), 152.4, both=True), y=50.8, z=38.1)
    tab = s3d.at(s3d.extrude("tab", s3d.rect(50.8, tab_depth), 50.8, both=True), y=139.7, z=-12.7)
    return s3d.join(rear, front, tab)


def column(name):
    return s3d.at(s3d.extrude(name, s3d.circle(50.8), 914.4, both=True))


def base_plate(name, w=711.2, d=812.8, t=152.4, bore_d=50.8, bore_y=209.55):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    bore(plate, bore_d, bore_y)
    return plate


def bore(plate, d, y):
    s3d.hole(plate, d, on=(0, y))


def handle_knob(name):
    return s3d.extrude(name, s3d.rect(50.8, 50.8), 50.8, both=True)
