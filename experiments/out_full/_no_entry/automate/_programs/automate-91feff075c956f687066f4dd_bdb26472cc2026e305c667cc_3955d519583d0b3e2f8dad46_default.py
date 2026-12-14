import sand3d as s3d


def shaft_support():
    block = block_body()
    upper_shaft = shaft(block, "upper_shaft", x=6.56, y=59.99, z=18.6, ry=90)
    lower_shaft = shaft(block, "lower_shaft", x=-6.57, y=-60.01, z=20.01, ry=90)
    return s3d.assembly("shaft_support", block, upper_shaft, lower_shaft)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    piece_body = s3d.at(shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", piece_body, frame, kind="prismatic", range=(-15, 15))
    s3d.joint(f"{name}_spin", piece_body, frame, kind="continuous")
    return piece_body


def block_body():
    bearing_block_piece = bearing_block("bearing_block_piece")
    bearing_block_piece = s3d.transform(bearing_block_piece, x=6.22, y=-0.01, z=19.31, rx=0, ry=0, rz=0)
    return s3d.group("block", bearing_block_piece)


def shaft_body(name):
    guide_shaft_piece = guide_shaft(f"{name}_piece")
    guide_shaft_piece = s3d.transform(guide_shaft_piece, x=0, y=0, z=0, rx=0, ry=90, rz=0)
    return s3d.group(name, guide_shaft_piece)


def bearing_block(name, w=100, length=200, h=38.59, bore_d=20, bore_pitch=120, z_offset=0.7):
    block = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    bore_frames = [
        s3d.local(block, 0, bore_pitch / 2, -z_offset, ry=90),
        s3d.local(block, 0, -bore_pitch / 2, z_offset, ry=90),
    ]
    s3d.hole(block, bore_d, on=bore_frames)
    return block


def guide_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 150.0, both=True), ry=90)
