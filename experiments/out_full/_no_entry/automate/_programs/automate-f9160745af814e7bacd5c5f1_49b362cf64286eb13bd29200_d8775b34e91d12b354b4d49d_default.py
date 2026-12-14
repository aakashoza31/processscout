import sand3d as s3d


def articulated_yoke_linkage():
    guide_rod = guide_rod_body()
    upper_yoke = yoke(guide_rod, "upper_yoke", x=0.03, z=15.04, rz=-11.82)
    crosshead = spinning_crosshead(upper_yoke, "crosshead", z=13, rx=-90, rz=-168.18)
    lower_yoke = yoke(
        crosshead,
        "lower_yoke",
        x=0.03,
        y=-4,
        rx=90,
        ry=-88.34,
        rz=-89.6,
        piece_ry=90,
        piece_rz=90,
        piece_y=-4,
        piece_z=0,
    )
    end_shaft = shaft(lower_yoke, "end_shaft", y=-13, rx=-90, ry=-81.61)
    return s3d.assembly("articulated_yoke_linkage", guide_rod, upper_yoke, crosshead, lower_yoke, end_shaft)


def yoke(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_y=0, piece_z=9, piece_ry=0, piece_rz=-78.18):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(yoke_body(name, y=piece_y, z=piece_z, ry=piece_ry, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_crosshead(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(crosshead_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(end_shaft_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def guide_rod_body():
    pivot_shaft_3 = pivot_shaft("guide_rod_pivot_shaft_3")
    pivot_shaft_3 = s3d.transform(pivot_shaft_3, x=0.03, y=0, z=7.54, rx=0, ry=0, rz=0)
    return s3d.group("guide_rod", pivot_shaft_3)


def yoke_body(name, y=0, z=9, ry=0, rz=-78.18):
    piece = clevis_yoke(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=y, z=z, rx=0, ry=ry, rz=rz)
    return s3d.group(name, piece)


def crosshead_body(name):
    cross_block_piece = cross_block(f"{name}_cross_block")
    cross_block_piece = s3d.transform(cross_block_piece, x=0.01, y=-2, z=0, rx=0, ry=0, rz=0.4)
    pivot_shaft_1 = pivot_shaft(f"{name}_pivot_shaft_1")
    pivot_shaft_1 = s3d.transform(pivot_shaft_1, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    pivot_shaft_2 = pivot_shaft(f"{name}_pivot_shaft_2")
    pivot_shaft_2 = s3d.transform(pivot_shaft_2, x=0.03, y=-4, z=0, rx=0, ry=90, rz=0.4)
    return s3d.group(name, cross_block_piece, pivot_shaft_1, pivot_shaft_2)


def end_shaft_body(name):
    piece = pivot_shaft(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-7.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def cross_block(name, x=7, y=11, z=7, bore_d=3, bore_offset=2):
    block = s3d.extrude(name, s3d.rect(x, y), z, both=True)
    vertical_bore(block, bore_d, bore_offset)
    cross_bore(block, bore_d, bore_offset)
    return block


def vertical_bore(block, d, offset):
    s3d.hole(block, d, on=s3d.local(block, y=offset))


def cross_bore(block, d, offset):
    s3d.hole(block, d, on=s3d.local(block, y=-offset, ry=90))


def clevis_yoke(name, w=15, d=10, h=18, bore_d=6, pitch=12.5, cross_d=2, base_h=8):
    bottom = -h / 2
    floor = bottom + base_h
    axis_z = h / 2 - d / 2
    ear_t = w - pitch
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h), z=bottom)
    ear = rounded_ear("ear", ear_t, d, axis_z - floor)
    ear = s3d.at(ear, x=pitch / 2, z=floor)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    base = s3d.join(base, ear, twin)
    base = pin_bore(base, bore_d, axis_z)
    return cross_drill(base, cross_d, bottom + base_h / 2)


def rounded_ear(name, thickness, diameter, stem_h):
    stem = s3d.extrude(name, s3d.rect(thickness, diameter), stem_h)
    cap = s3d.at(s3d.extrude("crown", s3d.circle(diameter), thickness, both=True), ry=90, z=stem_h)
    return s3d.join(stem, cap)


def pin_bore(ob, diameter, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height), normal=(1, 0, 0)))


def cross_drill(ob, diameter, height):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height)))


def pivot_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 15.0, both=True))
