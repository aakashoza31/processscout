import sand3d as s3d


def hinge():
    pin_core = pin_core_body()
    first_leaf = leaf(pin_core, "first_leaf", x=2.38, y=-0.25, z=0.02)
    second_leaf = hinge_leaf(pin_core, "second_leaf", x=2.38, y=-0.25, z=0.02, rz=62.12)
    return s3d.assembly("hinge", pin_core, first_leaf, second_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    first_leaf = s3d.at(first_leaf_body(f"{name}_first_leaf"), on=frame)
    s3d.joint(f"{name}_spin", first_leaf, frame, kind="continuous")
    return first_leaf


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    second_leaf = s3d.at(second_leaf_body(f"{name}_second_leaf"), on=frame)
    s3d.joint(f"{name}_spin", second_leaf, frame, kind="continuous")
    return second_leaf


def pin_core_body():
    hinge_pin_piece = hinge_pin("pin_core_hinge_pin")
    hinge_pin_piece = s3d.transform(hinge_pin_piece, x=2.38, y=-0.25, z=25.02)
    return s3d.group("pin_core", hinge_pin_piece)


def first_leaf_body(name):
    first_leaf_piece = hinge_leaf_a(f"{name}_piece")
    first_leaf_piece = s3d.transform(first_leaf_piece, x=0.03, y=5.25, z=25, rz=90)
    return s3d.group(name, first_leaf_piece)


def second_leaf_body(name):
    second_leaf_piece = hinge_leaf_b(f"{name}_piece")
    second_leaf_piece = s3d.transform(second_leaf_piece, x=-5, y=0, z=25)
    return s3d.group(name, second_leaf_piece)


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 50.0, both=True))


def hinge_leaf_a(name, width=13.5, thick=3.06, length=50, hole_d=2, pin_d=3, leaf_t=1.56):
    axis_x = -width / 2 + pin_d / 2
    axis_y = -thick / 2 + leaf_t
    leaf_left = axis_x + hole_d
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width / 2 - leaf_left, leaf_t), length, both=True),
        x=(width / 2 + leaf_left) / 2,
        y=axis_y - leaf_t / 2,
    )
    plate = add_knuckles(plate, axis_x, axis_y, pin_d, hole_d, leaf_t, length)
    plate = mounting_pair(plate, hole_d, pin_d, width / 2 - pin_d * 2, axis_y, length / 10, length * 0.6)
    plate = mounting_pair(plate, hole_d, pin_d, width / 2 - pin_d, axis_y, -length / 10, length * 0.6)
    return plate


def add_knuckles(plate, x, y, outer, bore, wall, length):
    pitch = length / 2
    span = length / 4
    knuckle = s3d.extrude("knuckle", s3d.circle(outer), span, both=True)
    bridge = s3d.at(s3d.extrude("web", s3d.rect(bore, wall), span, both=True), x=bore / 2, y=-wall / 2)
    knuckle = s3d.join(knuckle, bridge)
    knuckle = s3d.hole(knuckle, bore)
    knuckle = s3d.at(knuckle, rx=-90)
    copies = s3d.at(
        knuckle,
        on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, -length / 8), normal=(0, -1, 0), up=(0, 0, 1))),
    )
    return s3d.join(plate, copies)


def mounting_pair(plate, bore, sink, x, y, z, pitch):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, z), normal=(0, 1, 0), up=(0, 0, 1)))
    return s3d.hole(plate, bore, on=frames, csk=(sink, 90))


def hinge_leaf_b(name, width=14, thickness=4, length=50, barrel_d=4, pin_d=2, hole_small=1.83, hole_large=2.67):
    web_width = width - barrel_d
    wall = thickness / 2
    axis_x = width / 2 - barrel_d / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(web_width, wall), length, both=True),
        x=-barrel_d / 2,
        y=-wall / 2,
    )
    leaf = hinge_leaf_b_add_knuckles(leaf, axis_x, barrel_d, pin_d, length, wall)
    mounting_holes(leaf, hole_small, -wall / 2, length / 10, length, wall)
    mounting_holes(leaf, hole_large, -barrel_d, -length / 10, length, wall)
    return leaf


def hinge_leaf_b_add_knuckles(leaf, axis_x, diameter, pin_d, length, wall):
    span = length / 4
    barrel = s3d.at(s3d.extrude("knuckle", s3d.circle(diameter), span, both=True), rx=90)
    s3d.hole(barrel, pin_d, on=s3d.Frame((0, span / 2, 0), normal=(0, 1, 0)))
    bridge = s3d.at(s3d.extrude("root", s3d.rect(diameter / 2, span), wall), x=-diameter / 4)
    s3d.join(barrel, bridge)
    frames = s3d.grid(1, 2, 0, length / 2, on=s3d.Frame((axis_x, 0, length / 8), normal=(0, -1, 0)))
    return s3d.join(leaf, s3d.at(barrel, on=frames))


def mounting_holes(leaf, diameter, x, z, length, wall):
    frames = s3d.grid(1, 2, 0, length * 3 / 5, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
    s3d.hole(leaf, diameter, on=frames, depth=wall, csk=(diameter + wall / 2, 90))
