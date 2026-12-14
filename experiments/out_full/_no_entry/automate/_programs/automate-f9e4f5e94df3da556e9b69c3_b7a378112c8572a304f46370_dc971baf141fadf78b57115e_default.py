import sand3d as s3d


def sliding_plate_assembly():
    support_plate = support_plate_body()
    inner_carriage = inner_plate_carriage(
        support_plate, "inner_carriage", x=15.94, y=29.55, z=343.36, rx=93.09, ry=-20.63, rz=-17.56
    )
    backing_carriage = backing_plate_carriage(
        support_plate, "backing_carriage", x=-20, y=-92.08, z=336.95, rx=93.09, ry=-20.63, rz=-17.56
    )
    return s3d.assembly("sliding_plate_assembly", support_plate, inner_carriage, backing_carriage)


def inner_plate_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_carriage = s3d.at(inner_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", inner_carriage, frame, kind="prismatic", range=(0, 127))
    return inner_carriage


def backing_plate_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    backing_carriage = s3d.at(backing_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", backing_carriage, frame, kind="prismatic", range=(-127, 0))
    return backing_carriage


def support_plate_body():
    plate = rounded_plate_part("support_plate_piece")
    plate = s3d.transform(plate, x=0.67, y=-22.14, z=340.64, rx=3.09, ry=-20.63, rz=-17.56)
    return s3d.group("support_plate", plate)


def inner_carriage_body(name):
    plate = block(f"{name}_piece", sx=495.3, sy=88.9, sz=495.3)
    plate = s3d.transform(plate, z=-63.5, rx=90)
    return s3d.group(name, plate)


def backing_carriage_body(name):
    plate = block(f"{name}_piece", sx=520.7, sy=38.1, sz=520.7)
    plate = s3d.transform(plate, z=19.05, rx=90)
    return s3d.group(name, plate)


def rounded_plate_part(name, w=520.7, t=107.95, d=520.7):
    plate = s3d.extrude(name, s3d.rect(w, d, r=85), t, both=True)
    return s3d.at(plate, rx=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
