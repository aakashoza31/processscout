import sand3d as s3d


def adjustable_linkage():
    base_link = base_link_body()
    sliding_carriage = carriage(base_link, "sliding_carriage", x=-45, y=0.02, z=60.01)
    connecting_link = link(sliding_carriage, "connecting_link", z=-60, rz=90)
    end_bracket = bracket(connecting_link, "end_bracket", y=-90, z=20, rx=180, rz=-90)
    return s3d.assembly("adjustable_linkage", base_link, sliding_carriage, connecting_link, end_bracket)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(0, 10))
    s3d.joint(f"{name}_spin", carriage_body, frame, kind="continuous")
    return carriage_body


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body = s3d.at(connecting_link_body(name), on=frame)
    s3d.joint(f"{name}_slide", link_body, frame, kind="prismatic", range=(0, 40))
    s3d.joint(f"{name}_spin", link_body, frame, kind="continuous")
    return link_body


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(end_bracket_body(name), on=frame)
    s3d.joint(f"{name}_slide", bracket_body, frame, kind="prismatic", range=(0, 10))
    s3d.joint(f"{name}_spin", bracket_body, frame, kind="continuous")
    return bracket_body


def base_link_body():
    link_piece = link_bar("link_bar_2")
    s3d.transform(link_piece, x=0, y=0.02, z=65.01)
    pin_left = pivot_pin("pivot_pin_2")
    s3d.transform(pin_left, x=-45, y=0.02, z=60.01)
    pin_right = pivot_pin("pivot_pin_4")
    s3d.transform(pin_right, x=45, y=0.02, z=60.01)
    return s3d.group("base_link", link_piece, pin_left, pin_right)


def sliding_carriage_body(name):
    clevis_piece = clevis_bracket(f"{name}_clevis_bracket")
    s3d.transform(clevis_piece, x=-5, y=0, z=-25, rz=90)
    pin_piece = pivot_pin(f"{name}_pivot_pin")
    s3d.transform(pin_piece, z=-50)
    return s3d.group(name, clevis_piece, pin_piece)


def connecting_link_body(name):
    bar_piece = link_bar(f"{name}_link_bar")
    s3d.transform(bar_piece, y=-45, z=5, rz=90)
    pin_piece = pivot_pin(f"{name}_pivot_pin")
    s3d.transform(pin_piece, y=-90, z=10)
    return s3d.group(name, bar_piece, pin_piece)


def end_bracket_body(name):
    piece = clevis_bracket(f"{name}_piece")
    s3d.transform(piece, x=5, z=-15, rx=180, rz=90)
    return s3d.group(name, piece)


def clevis_bracket(name, w=30, d=40, h=50):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.at(s3d.extrude("opening", s3d.rect(w, 30), 30, both=True), y=-5)
    body = s3d.cut(body, opening)
    s3d.hole(body, 10, on=s3d.Frame((0, -5, 20)), depth=10)
    s3d.hole(body, 10, on=s3d.Frame((0, -5, -20)), depth=10)
    s3d.hole(body, 10, on=s3d.Frame((0.59, 15, 0.39), normal=(0, 1, 0)), depth=10)
    return body


def link_bar(name, length=120, width=30, thickness=10, bore_d=10, spacing=30):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, bore_d, on=s3d.grid(2, 1, spacing).move(x=30))
    s3d.hole(bar, bore_d, on=s3d.grid(2, 1, spacing).move(x=-30))
    return bar


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 20.0, both=True))
