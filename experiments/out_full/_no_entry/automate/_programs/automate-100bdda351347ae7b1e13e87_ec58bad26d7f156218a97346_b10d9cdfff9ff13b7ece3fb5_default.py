import math
import sand3d as s3d


def hinge():
    hinge_leaves = hinge_leaves_body()
    pin_carrier = carrier(hinge_leaves, "pin_carrier", x=1.7, y=-25.4, z=13, rx=-90, ry=49.59)
    return s3d.assembly("hinge", hinge_leaves, pin_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carrier = s3d.at(pin_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin_carrier, frame, kind="prismatic", range=(-5.1, 5.1))
    s3d.joint(f"{name}_spin", pin_carrier, frame, kind="continuous")
    return pin_carrier


def hinge_leaves_body():
    three_knuckle_leaf_piece = s3d.transform(
        three_knuckle_leaf("hinge_leaves_three_knuckle_leaf"), x=5.81, y=0, z=8.17, rx=0, ry=49.59, rz=0
    )
    two_knuckle_leaf_piece = s3d.transform(
        two_knuckle_leaf("hinge_leaves_two_knuckle_leaf"), x=-4.64, y=0, z=13, rx=0, ry=0, rz=0
    )
    return s3d.group("hinge_leaves", three_knuckle_leaf_piece, two_knuckle_leaf_piece)


def pin_carrier_body(name):
    pin_carrier_piece = s3d.transform(hinge_pin(f"{name}_piece"), x=0, y=0, z=25.4, rx=90, ry=0, rz=0)
    return s3d.group(name, pin_carrier_piece)


def three_knuckle_leaf(
    name,
    w=17.49,
    length=50.8,
    h=4.81,
    pin_d=2.78,
    root_x=-3.94,
    axis_x=-6.34,
    knuckle_pitch=21.01,
    hole_d=4.19,
    hole_pitch=18.26,
    hole_x=1.6,
    sink_d=5.38,
):
    t = (h - pin_d) / 2
    right = w / 2
    leaf = s3d.at(s3d.extrude(name, s3d.rect(right - root_x, length), t), x=(right + root_x) / 2, z=pin_d / 2)
    leaf = s3d.join(leaf, curled_knuckles(h, pin_d, length, knuckle_pitch, axis_x, root_x))
    return mounting_holes(leaf, hole_d, sink_d, hole_pitch, hole_x)


def curled_knuckles(d, bore, length, pitch, axis_x, root_x):
    gap = 60
    end = 90 + 360 - gap
    profile = s3d.poly(
        [
            s3d.arc(center=(0, 0), r=d / 2, start=90, end=end),
            (bore / 2 * math.cos(math.radians(end)), bore / 2 * math.sin(math.radians(end))),
            s3d.arc(center=(0, 0), r=bore / 2, start=end, end=90),
        ]
    )
    span = length - 2 * pitch
    curl = s3d.at(s3d.extrude("curl", profile, span, both=True), rx=90, x=axis_x)
    tab = s3d.at(
        s3d.extrude("neck", s3d.rect(root_x - axis_x, span), (d - bore) / 2), x=(axis_x + root_x) / 2, z=bore / 2
    )
    curl = s3d.join(curl, tab)
    return s3d.at(curl, on=s3d.grid(1, 3, 0, pitch))


def mounting_holes(leaf, d, sink_d, pitch, x):
    return s3d.hole(leaf, d, csk=(sink_d, 82), on=s3d.grid(1, 3, 0, pitch, on=s3d.bbox(leaf, "-Z")).move(x=x))


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.77), 50.8, both=True), rx=90)


def two_knuckle_leaf(
    name,
    width=17.49,
    length=50.8,
    thickness=1.02,
    barrel_d=4.81,
    bore_d=2.78,
    knuckle_length=12.07,
    knuckle_pitch=21.06,
    edge_x=3.94,
    axis_x=6.34,
    hole_d=4.19,
    sink_d=5.38,
    hole_pitch=18.26,
):
    radius = barrel_d / 2
    left = -width / 2
    sheet_z = radius - thickness / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(edge_x - left, length), thickness, both=True), x=(edge_x + left) / 2, z=sheet_z
    )
    tabs = s3d.at(
        s3d.extrude("tabs", s3d.rect(axis_x - edge_x, knuckle_length), thickness, both=True),
        on=s3d.grid(1, 2, 0, knuckle_pitch),
        x=(axis_x + edge_x) / 2,
        z=sheet_z,
    )
    plate = s3d.join(plate, tabs)
    plate = two_knuckle_leaf_mounting_holes(plate, hole_d, sink_d, hole_pitch, (left + axis_x) / 2, radius - thickness)
    roll = rolled_knuckle(barrel_d, bore_d, knuckle_length)
    rolls = s3d.at(roll, on=s3d.grid(1, 2, 0, knuckle_pitch), x=axis_x)
    return s3d.join(plate, rolls)


def two_knuckle_leaf_mounting_holes(ob, diameter, sink_d, pitch, x, bottom):
    frames = s3d.grid(1, 3, 0, pitch, on=s3d.Frame((x, 0, bottom), normal=(0, 0, -1)))
    return s3d.hole(ob, diameter, on=frames, csk=(sink_d, 82))


def rolled_knuckle(diameter, bore, length):
    profile = s3d.poly([s3d.arc(r=diameter / 2, start=140, end=450), s3d.arc(r=bore / 2, start=450, end=140)])
    return s3d.at(s3d.extrude("roll", profile, length, both=True), rx=90)
