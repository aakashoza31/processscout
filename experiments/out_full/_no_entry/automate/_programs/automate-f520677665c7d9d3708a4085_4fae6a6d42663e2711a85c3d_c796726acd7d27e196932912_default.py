import sand3d as s3d


def shaft_bearing():
    fixed_support = fixed_support_body()
    rotating_member = member(fixed_support, "rotating_member", x=0.02, y=0.03, z=20.03, rx=-90)
    return s3d.assembly("shaft_bearing", fixed_support, rotating_member)


def member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_member = s3d.at(rotating_member_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_member, frame, kind="continuous")
    return rotating_member


def fixed_support_body():
    bearing_block_piece = bearing_block("bearing_block_piece")
    bearing_block_piece = s3d.transform(bearing_block_piece, x=0.02, y=0.03, z=20.03)
    return s3d.group("fixed_support", bearing_block_piece)


def rotating_member_body(name):
    axle_shaft_piece = axle_shaft(f"{name}_piece")
    axle_shaft_piece = s3d.transform(axle_shaft_piece, x=0, y=0, z=0, rx=90)
    return s3d.group(name, axle_shaft_piece)


def bearing_block(name, w=40, d=40, h=40, bore_d=20):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), d, both=True), rx=90)
    s3d.cut(block, bore)
    return block


def axle_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 80.0, both=True), rx=90)
