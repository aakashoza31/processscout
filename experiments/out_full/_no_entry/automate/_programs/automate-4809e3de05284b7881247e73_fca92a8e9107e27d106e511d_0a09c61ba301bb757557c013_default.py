import sand3d as s3d


def sliding_rod_mechanism():
    fixed_rod = fixed_rod_body()
    moving_carriage = carriage(fixed_rod, "moving_carriage", z=16.9, ry=-90)
    return s3d.assembly("sliding_rod_mechanism", fixed_rod, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-222.5, 205.7))
    return sliding_carriage


def fixed_rod_body():
    guide_rod_piece = s3d.at(guide_rod("guide_rod"), z=16.9)
    return s3d.group("fixed_rod", guide_rod_piece)


def moving_carriage_body(name):
    piece = sliding_carriage(f"{name}_piece")
    piece = s3d.transform(piece, x=7, y=0, z=8.44, rx=0, ry=90, rz=-90)
    return s3d.group(name, piece)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 500.0, both=True), ry=90)


def sliding_carriage(
    name,
    w=70.1,
    h=140.7,
    t=1.27,
    corner=10.16,
    plate_y=15,
    rim_depth=7.62,
    collar_d=31.2,
    bore_d=25.4,
    collar_length=21,
    collar_y=-7,
    web_w=24,
    web_h=20,
    slot_l=22,
    slot_d=8,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner), t), rx=90, y=plate_y + t)
    rim = edge_returns(w=w, h=h, t=t, r=corner, depth=rim_depth)
    rim = s3d.at(rim, rx=90, y=plate_y + t + rim_depth)
    plate = s3d.join(plate, rim)
    plate = bottom_slot(plate, w, h, corner, plate_y, slot_l, slot_d)
    collar = split_collar(collar_d, bore_d, collar_length, collar_y, t)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(web_w, web_h), plate_y - collar_y - collar_d / 4),
        rx=90,
        y=plate_y,
    )
    return s3d.join(plate, web, collar)


def edge_returns(w, h, t, r, depth):
    rim = s3d.extrude("returns", s3d.rect(w, h, r=r), depth)
    rim = s3d.pocket(rim, s3d.rect(w - 4 * t, h - 4 * t, r=r - 2 * t))
    opening = s3d.at(s3d.extrude("top opening", s3d.rect(w - 2 * r, 4 * t), depth * 2), y=h / 2, z=-depth / 2)
    rim = s3d.cut(rim, opening)
    right = s3d.at(
        s3d.extrude("right relief", s3d.rect(4 * t, 4 * r), depth * 2),
        x=w / 2,
        y=-4 * r,
        z=-depth / 2,
    )
    left = s3d.at(
        s3d.extrude("left relief", s3d.rect(4 * t, 2 * r), depth * 2),
        x=-w / 2,
        y=-4 * r,
        z=-depth / 2,
    )
    return s3d.cut(rim, right, left)


def bottom_slot(plate, w, h, corner, y, length, diameter):
    frame = s3d.Frame((-w / 4, y, -h / 2 + corner), (0, -1, 0), (0, 0, 1))
    return s3d.pocket(plate, s3d.slot(length, diameter), on=frame)


def split_collar(d, bore, length, y, t):
    collar = s3d.extrude("collar", s3d.circle(d), length, both=True)
    collar = s3d.hole(collar, bore)
    collar = s3d.at(collar, ry=90, y=y)
    slit = s3d.at(s3d.box("split", length + 2 * t, 2 * t, d / 2), y=y, z=0)
    collar = s3d.cut(collar, slit)
    ear = s3d.at(s3d.box("ear", length + 2 * t, 2 * t, 8 * t), y=y - 2 * t, z=d / 2 - 3 * t)
    other = s3d.transform(s3d.copy(ear), y=4 * t)
    collar = s3d.join(collar, ear, other)
    frame = s3d.Frame((0, y - 3 * t, d / 2 + 2 * t), (0, -1, 0), (0, 0, 1))
    return s3d.hole(collar, 2 * t, on=frame)
