import sand3d as s3d


def door_hinge():
    stationary_leaf = stationary_leaf_body()
    pin_carrier = carrier(stationary_leaf, "pin_carrier", x=-21.57, y=0.05, z=46.46, rx=-90, ry=-89.25)
    swinging_leaf = door_leaf(stationary_leaf, "swinging_leaf", x=-21.57, y=-9.95, z=46.46, rx=-90, ry=-28.22)
    return s3d.assembly("door_hinge", stationary_leaf, pin_carrier, swinging_leaf)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carrier = s3d.at(pin_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pin_carrier, frame, kind="continuous")
    return pin_carrier


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_leaf = s3d.at(swinging_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_leaf, frame, kind="continuous")
    return swinging_leaf


def stationary_leaf_body():
    piece = three_knuckle_leaf("stationary_leaf_piece")
    return s3d.group("stationary_leaf", s3d.transform(piece, x=0.49, y=0.05, z=50.88, rx=180, ry=11.32, rz=180))


def pin_carrier_body(name):
    piece = hinge_pin(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=0, y=0, z=0, rx=0, ry=0, rz=0))


def swinging_leaf_body(name):
    piece = two_knuckle_leaf(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=0, y=22.5, z=10, rx=-90, ry=0, rz=-90))


def three_knuckle_leaf(
    name,
    w=55,
    length=100,
    shaft_d=10,
    bore_d=7,
    plate_t=3,
    plate_top=-0.5,
    gap_edge=16.93,
    pitch=40,
):
    axis_x = (w - shaft_d) / 2
    plate_w = gap_edge + w / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_w, length), plate_t, both=True),
        x=(gap_edge - w / 2) / 2,
        z=plate_top - plate_t / 2,
    )
    frames = s3d.grid(1, 3, 0, pitch)
    return add_knuckles(leaf, frames, axis_x, gap_edge, pitch / 2, shaft_d, bore_d, plate_t, plate_top)


def add_knuckles(leaf, frames, axis_x, gap_edge, knuckle_l, shaft_d, bore_d, plate_t, plate_top):
    tang = s3d.at(
        s3d.extrude("tang", s3d.rect(axis_x - gap_edge, knuckle_l), plate_t, both=True),
        x=(axis_x + gap_edge) / 2,
        z=plate_top - plate_t / 2,
    )
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(shaft_d), knuckle_l, both=True), x=axis_x, rx=90)
    knuckle = s3d.join(barrel, tang)
    s3d.hole(knuckle, bore_d, on=s3d.Frame((axis_x, knuckle_l / 2, 0), (0, 1, 0)))
    return s3d.join(leaf, s3d.at(knuckle, on=frames))


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 100.0, both=True))


def two_knuckle_leaf(
    name,
    width=55,
    length=100,
    thickness=3,
    barrel_d=10,
    bore_d=7,
    barrel_length=20,
    pitch=40,
    edge_x=15.53,
):
    axis_x = (width - barrel_d) / 2
    plate_width = width / 2 + edge_x
    plate_z = -(bore_d - thickness) / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_width, length), thickness, both=True),
        x=(edge_x - width / 2) / 2,
        z=plate_z,
    )
    return two_knuckle_leaf_add_knuckles(
        leaf, axis_x, edge_x, plate_z, thickness, barrel_d, bore_d, barrel_length, pitch
    )


def two_knuckle_leaf_add_knuckles(leaf, axis_x, edge_x, plate_z, thickness, barrel_d, bore_d, barrel_length, pitch):
    frames = s3d.grid(1, 2, 0, pitch)
    tabs = s3d.at(
        s3d.extrude("tabs", s3d.rect(axis_x - edge_x, barrel_length), thickness, both=True),
        on=frames,
        x=(axis_x + edge_x) / 2,
        z=plate_z,
    )
    barrels = s3d.at(
        s3d.extrude("knuckles", s3d.circle(barrel_d), barrel_length, both=True),
        on=frames,
        x=axis_x,
        rx=90,
    )
    leaf = s3d.join(leaf, tabs, barrels)
    return s3d.hole(leaf, bore_d, on=s3d.Frame((axis_x, 0, 0), normal=(0, 1, 0)))
