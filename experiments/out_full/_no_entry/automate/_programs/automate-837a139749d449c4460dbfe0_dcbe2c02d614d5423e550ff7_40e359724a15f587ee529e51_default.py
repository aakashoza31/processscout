import sand3d as s3d


def telescoping_fixture():
    fixed_support = fixed_support_body()
    outer_carriage = carriage(fixed_support, "outer_carriage", x=-0.03, y=0.01, z=25.43, rx=180)
    middle_carriage = sliding_carriage(outer_carriage, "middle_carriage", z=-30)
    inner_carriage = sliding_carriage_(middle_carriage, "inner_carriage", z=-30)
    return s3d.assembly("telescoping_fixture", fixed_support, outer_carriage, middle_carriage, inner_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_carriage = s3d.at(outer_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", outer_carriage, frame, kind="prismatic", range=(-90, 25.4))
    return outer_carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    middle_carriage = s3d.at(middle_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", middle_carriage, frame, kind="prismatic", range=(0, 30))
    return middle_carriage


def sliding_carriage_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_carriage = s3d.at(inner_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", inner_carriage, frame, kind="prismatic", range=(0, 30))
    return inner_carriage


def fixed_support_body():
    mounting_plate_piece = mounting_plate("mounting_plate_piece")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=-0.03, y=0.01, z=72.73)
    return s3d.group("fixed_support", mounting_plate_piece)


def outer_carriage_body(name):
    outer_carriage_piece = tube(f"{name}_piece", d=110, length=30, bore=20)
    outer_carriage_piece = s3d.transform(outer_carriage_piece, z=-15)
    return s3d.group(name, outer_carriage_piece)


def middle_carriage_body(name):
    middle_carriage_piece = tube(f"{name}_piece", d=80, length=30, bore=5)
    middle_carriage_piece = s3d.transform(middle_carriage_piece, z=-15)
    return s3d.group(name, middle_carriage_piece)


def inner_carriage_body(name):
    inner_carriage_piece = tube(f"{name}_piece", d=50, length=30, bore=20)
    inner_carriage_piece = s3d.transform(inner_carriage_piece, z=-15)
    return s3d.group(name, inner_carriage_piece)


def mounting_plate(name, width=400, depth=200, overall_height=145.4, pin_d=20, pin_length=120, pin_pitch=100):
    thickness = overall_height - pin_length
    plate_z = -overall_height / 2 + thickness / 2
    pin_base = -overall_height / 2 + thickness
    plate = s3d.at(s3d.extrude("plate", s3d.rect(width, depth, r=12), thickness, both=True), z=plate_z)
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_length), on=s3d.grid(3, 1, pin_pitch), z=pin_base)
    s3d.join(plate, pins)
    return plate


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)
