import sand3d as s3d


def linear_guide():
    support = support_body()
    sliding_carriage = carriage(support, "sliding_carriage", x=-0.04, y=-0.03, z=40.01)
    return s3d.assembly("linear_guide", support, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-40, 0))
    return sliding_carriage


def support_body():
    shaft_base_piece = shaft_base("shaft_base_piece")
    shaft_base_piece = s3d.transform(shaft_base_piece, x=-0.04, y=-0.03, z=20.01)
    return s3d.group("support", shaft_base_piece)


def sliding_carriage_body(name):
    piece = guide_bushing(f"{name}_piece")
    piece = s3d.transform(piece, z=10)
    return s3d.group(name, piece)


def guide_bushing(name, width=40, depth=40, height=20, bore_d=15):
    corner = width * 0.1125
    body = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), height, both=True)
    s3d.hole(body, bore_d)
    return body


def shaft_base(name, width=40, depth=40, height=20, shaft_d=15, shaft_length=20, corner=5):
    base = s3d.extrude("base", s3d.rect(width, depth, chamfer=corner), height)
    base = s3d.at(base, z=-height)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length)
    s3d.join(base, shaft)
    return base
