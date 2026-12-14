import sand3d as s3d


def storage_chest():
    part_c = part_c_body()
    hinged_panel = liner(part_c, "hinged_panel", x=245, y=-25, z=580.04, rx=90)
    sliding_cover = lid(hinged_panel, "sliding_cover", x=-304.83, y=10.04, z=290, ry=90, rz=-1.89)
    pivoting_handle = handle(sliding_cover, "pivoting_handle", x=300, y=35, z=314.35, ry=90)
    return s3d.assembly("storage_chest", part_c, hinged_panel, sliding_cover, pivoting_handle)


def liner(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_panel = s3d.at(hinged_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_panel, frame, kind="continuous")
    return hinged_panel


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cover = s3d.at(sliding_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cover, frame, kind="prismatic", range=(-9.3, 0))
    return sliding_cover


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_handle = s3d.at(pivoting_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_handle, frame, kind="continuous")
    return pivoting_handle


def part_c_body():
    chest_enclosure_piece = chest_enclosure("chest_enclosure_piece")
    chest_enclosure_piece = s3d.transform(chest_enclosure_piece, x=0, y=0, z=307.54, rx=0, ry=0, rz=0)
    return s3d.group("part_c_body", chest_enclosure_piece)


def hinged_panel_body(name):
    hinged_panel_piece = block(f"{name}_piece", sx=610, sy=580, sz=2)
    hinged_panel_piece = s3d.transform(hinged_panel_piece, x=-304.8, y=11.03, z=0, rx=90, ry=0, rz=-1.89)
    return s3d.group(name, hinged_panel_piece)


def sliding_cover_body(name):
    sliding_cover_piece = block(f"{name}_piece", sx=610, sy=600, sz=35)
    sliding_cover_piece = s3d.transform(sliding_cover_piece, x=300, y=17.5, z=9.35, rx=0, ry=90, rz=90)
    return s3d.group(name, sliding_cover_piece)


def pivoting_handle_body(name):
    pivoting_handle_piece = block(f"{name}_piece", sx=100, sy=610, sz=35)
    pivoting_handle_piece = s3d.transform(pivoting_handle_piece, x=26.97, y=45.59, z=0, rx=90, ry=0, rz=40.1)
    return s3d.group(name, pivoting_handle_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def chest_enclosure(name, w=850, d=660, h=615):
    t = 30
    wall_h = h - t
    zc = -t / 2
    left = s3d.extrude("left", s3d.rect(90, d), wall_h, both=True)
    left = s3d.at(left, x=-w / 2 + 45, z=zc)
    right = s3d.extrude("right", s3d.rect(75, d), wall_h, both=True)
    right = s3d.at(right, x=w / 2 - 37.5, z=zc)
    divider = s3d.extrude("divider", s3d.rect(t, d), wall_h, both=True)
    divider = s3d.at(divider, x=230, z=zc)
    back = s3d.extrude("back", s3d.rect(w, 50), wall_h, both=True)
    back = s3d.at(back, y=d / 2 - 25, z=zc)
    return s3d.join(left, right, divider, back)
