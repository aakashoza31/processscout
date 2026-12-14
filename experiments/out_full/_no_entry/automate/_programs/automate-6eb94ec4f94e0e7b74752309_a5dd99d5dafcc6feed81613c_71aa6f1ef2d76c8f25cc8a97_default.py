import sand3d as s3d


def square_plate_housing():
    base_plate_support = base_plate_support_body()
    upper_guide = guide(base_plate_support, "upper_guide", x=50.05, y=-50.03, z=0.04, rx=90)
    lower_guide = guide(base_plate_support, "lower_guide", x=-49.95, y=49.97, z=0.04, rx=90, rz=180)
    left_guide = guide(base_plate_support, "left_guide", x=-49.95, y=-50.03, z=0.04, rx=90, rz=-90)
    right_guide = guide(base_plate_support, "right_guide", x=50.05, y=49.97, z=0.04, rx=90, rz=90)
    bored_plate_carriage = plate_carriage(lower_guide, "bored_plate_carriage", y=50, rz=-180)
    return s3d.assembly(
        "square_plate_housing",
        base_plate_support,
        upper_guide,
        lower_guide,
        left_guide,
        right_guide,
        bored_plate_carriage,
    )


def guide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide = s3d.at(guide_body(name), on=frame)
    s3d.joint(f"{name}_slide", guide, frame, kind="prismatic", range=(-100, 0))
    return guide


def plate_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(bored_plate_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(0, 9))
    return carriage


def base_plate_support_body():
    base_plate_support_piece = base_plate("base_plate_support_piece")
    base_plate_support_piece = s3d.transform(base_plate_support_piece, x=0.05, y=-0.03, z=4.54)
    return s3d.group("base_plate_support", base_plate_support_piece)


def guide_body(name):
    guide_piece = block(f"{name}_piece", 109, 9, 50)
    guide_piece = s3d.transform(guide_piece, x=-54.5, y=25, z=4.5, rx=90)
    return s3d.group(name, guide_piece)


def bored_plate_carriage_body(name):
    carriage_piece = bored_plate(f"{name}_piece")
    carriage_piece = s3d.transform(carriage_piece, x=50, y=4.5, z=-50, rx=90)
    return s3d.group(name, carriage_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def base_plate(name):
    return block(name, 100, 100, 9)


def bored_plate(name, w=100, d=100, t=9, bore_d=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d)
    return plate
