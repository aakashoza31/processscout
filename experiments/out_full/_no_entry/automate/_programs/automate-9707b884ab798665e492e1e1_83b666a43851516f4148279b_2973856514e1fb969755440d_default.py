import sand3d as s3d
import math


def hinged_access_panel():
    upper_hinge_mount = upper_hinge_mount_body()
    upper_hinge_pin = spinning_hinge_pin(upper_hinge_mount, "upper_hinge_pin", x=-166.44, y=8.49, z=32.44, rx=180)
    door_and_handle = handle(upper_hinge_pin, "door_and_handle", z=-29.6)
    lower_hinge_pin = spinning_hinge_pin(door_and_handle, "lower_hinge_pin", z=-483)
    lower_hinge_mount = hinge_mount(lower_hinge_pin, "lower_hinge_mount", z=0.3, rx=180)
    return s3d.assembly(
        "hinged_access_panel", upper_hinge_mount, upper_hinge_pin, door_and_handle, lower_hinge_pin, lower_hinge_mount
    )


def spinning_hinge_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge_pin = s3d.at(hinge_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge_pin, frame, kind="continuous")
    return hinge_pin


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    access_door_panel = s3d.at(door_and_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", access_door_panel, frame, kind="continuous")
    return access_door_panel


def hinge_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_hinge_mount = s3d.at(lower_hinge_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lower_hinge_mount, frame, kind="continuous")
    return lower_hinge_mount


def upper_hinge_mount_body():
    spacer = s3d.transform(hinge_mounting_spacer("hinge_mounting_spacer_1"), x=-177.79, y=17.17, z=47.44, rx=90)
    leaf = s3d.transform(hinge_leaf_a("hinge_leaf_a_2"), x=-174.03, y=9.21, z=47.19, rx=90)
    return s3d.group("upper_hinge_mount", spacer, leaf)


def hinge_pin_body(name):
    piece = s3d.transform(hinge_pin(f"{name}_piece"), z=-14.65, rx=90)
    return s3d.group(name, piece)


def door_and_handle_body(name):
    panel = s3d.transform(access_door_panel(f"{name}_access_door_panel"), x=175.5, y=-8.68, z=-241.3)
    leaf1 = s3d.transform(hinge_leaf_b(f"{name}_hinge_leaf_b_1"), x=7.59, y=-0.72, z=14.75, rx=-90)
    grip = s3d.transform(pull_handle(f"{name}_pull_handle"), x=332.5, y=11.42, z=-241.3, ry=-90, rz=180)
    leaf2 = s3d.transform(hinge_leaf_b(f"{name}_hinge_leaf_b_2"), x=7.59, y=-0.72, z=-497.85, rx=-90)
    return s3d.group(name, panel, leaf1, grip, leaf2)


def lower_hinge_mount_body(name):
    leaf = s3d.transform(hinge_leaf_a(f"{name}_hinge_leaf_a"), x=-7.59, y=0.72, z=14.75, rx=90)
    spacer = s3d.transform(hinge_mounting_spacer(f"{name}_hinge_mounting_spacer"), x=-11.35, y=8.68, z=15, rx=90)
    return s3d.group(name, leaf, spacer)


def hinge_mounting_spacer(name, w=16.3, length=30, t=6.35, hole_d=4.5, end_r=5, bow=0.72, hole_x=-0.15, hole_pitch=14):
    left = -w / 2
    cx = left + bow + end_r
    cy = length / 2 - end_r
    outline = s3d.poly(
        [
            (w / 2, -length / 2),
            (w / 2, length / 2),
            (cx, length / 2),
            s3d.arc(center=(cx, cy), r=end_r, start=90, end=180),
            s3d.spline([(left + bow, cy), (left, 0), (left + bow, -cy)]),
            s3d.arc(center=(cx, -cy), r=end_r, start=180, end=270),
            (w / 2, -length / 2),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return mounting_holes(plate, hole_d, hole_x, hole_pitch)


def mounting_holes(plate, diameter, x, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, 0, 0))))


def hinge_leaf_a(
    name,
    w=24.05,
    d=30.72,
    t=10.31,
    hole_d=4.5,
    knuckle_d=8,
    axis_x=7.59,
    axis_z=0.72,
    bottom=-4.78,
    leaf_edge=3.59,
    pitch=15,
    knuckle_l=7.39,
    corner=5,
    crown_d=178,
    outer_r=75,
):
    y_mid = 0.25
    leaf_left = axis_x + knuckle_d / 2 - w + 0.55
    depth = 2 * pitch
    height = -bottom + 0.22
    right_bottom = leaf_edge + height / 4
    curve_x = leaf_left + outer_r
    corner_y = depth / 2 - corner
    corner_x = curve_x - math.sqrt((outer_r - corner) ** 2 - corner_y**2)
    angle = math.degrees(math.atan2(corner_y, curve_x - corner_x))
    profile = s3d.poly(
        [
            (right_bottom, -depth / 2),
            (corner_x, -depth / 2),
            s3d.arc(center=(corner_x, -corner_y), r=corner, start=270, end=180 + angle),
            s3d.arc(center=(curve_x, 0), r=outer_r, start=180 + angle, end=180 - angle),
            s3d.arc(center=(corner_x, corner_y), r=corner, start=180 - angle, end=90),
            (right_bottom, depth / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, height), y=y_mid, z=bottom)
    plate = s3d.fillet(plate, 2, edges="top")
    crown = s3d.at(s3d.sphere("crown", crown_d), x=1.89, y=y_mid, z=-crown_d + 0.22)
    plate = s3d.intersect(plate, crown)
    edge_profile = s3d.poly(
        [(leaf_left, bottom), (right_bottom, bottom), (leaf_edge, height + bottom), (leaf_left, height + bottom)]
    )
    edge_tool = s3d.at(s3d.extrude("edge slope", edge_profile, depth, both=True), rx=90, y=y_mid)
    plate = s3d.intersect(plate, edge_tool)
    plate = s3d.soften(plate, 0.5)
    plate = fasteners(plate, hole_d, axis_x - 11.5, y_mid, pitch - 1, height + bottom)
    knuckle = hinge_knuckle(knuckle_d, knuckle_l, axis_x, axis_z, bottom, leaf_edge)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, y_mid - pitch / 4, 0)))
    return s3d.join(plate, s3d.at(knuckle, on=frames))


def fasteners(ob, d, x, y, pitch, top):
    return s3d.hole(ob, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))), csk=(d * 2, 90))


def hinge_knuckle(d, length, x, z, bottom, edge):
    barrel = s3d.extrude("knuckle", s3d.circle(d), length, both=True)
    barrel = s3d.fillet(barrel, 0.3, edges="top bottom")
    barrel = s3d.hole(barrel, 3)
    barrel = s3d.at(barrel, rx=90, x=x, z=z)
    web = s3d.extrude(
        "web", s3d.poly([(edge, bottom), (x - d / 4, bottom), (x + d / 4, z - d / 2), (edge, z)]), length, both=True
    )
    return s3d.join(barrel, s3d.at(web, rx=90))


def access_door_panel(name, w=354, t=6.35, h=606.6):
    panel = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    turn = s3d.grid(1, 2, 0, 14).turn(rx=90)
    s3d.hole(panel, 4, on=turn.move(x=-w / 2 + 12, y=h / 2 - 38))
    s3d.hole(panel, 4, on=turn.move(x=-w / 2 + 12, y=-h / 2 + 38))
    pair = s3d.grid(1, 2, 0, 90).turn(rx=90)
    s3d.hole(panel, 4, on=pair.move(x=w / 2 - 20, y=45))
    return panel


def hinge_pin(name, diameter=3, length=29.9):
    pin = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    s3d.chamfer(pin, 0.3, edges="top bottom", angle=45)
    return pin


def hinge_leaf_b(
    name,
    w=23.5,
    d=30,
    bottom=-4.78,
    axis_x=-7.59,
    axis_z=0.72,
    barrel_d=8,
    barrel_l=7.6,
    pitch=14.95,
    hole_d=4.5,
    screw_pitch=14,
):
    left = axis_x + barrel_d / 2
    edge = 11.2
    end = 6.2
    cy = -0.25
    outline = s3d.poly(
        [
            (left, cy - d / 2),
            (end, cy - d / 2),
            s3d.tangent_arc((edge, cy - 10)),
            s3d.arc(center=(-63.09, cy), r=75, start=-7.662, end=7.662),
            s3d.tangent_arc((end, cy + d / 2)),
            (left, cy + d / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, -bottom + 1), z=bottom)
    crown = s3d.at(s3d.sphere("crown", 178), x=-1.89, y=cy, z=-88.78 - 178 / 2)
    plate = s3d.intersect(plate, crown)
    plate = s3d.fillet(plate, 0.5, edges="all")
    plate = screw_holes(plate, hole_d, screw_pitch, cy)
    knuckle = hinge_leaf_b_hinge_knuckle(axis_x, axis_z, barrel_d, barrel_l, bottom)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 2, 0, pitch), y=cy + (d - barrel_l - pitch) / 2)
    return s3d.join(plate, knuckles)


def screw_holes(ob, d, pitch, cy):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((3.91, cy, 0.1)))
    s3d.hole(ob, d * 2, on=frames, depth=0.68)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((3.91, cy, -0.58)))
    return s3d.hole(ob, d, on=frames, csk=(d * 2, 90))


def hinge_leaf_b_hinge_knuckle(x, z, d, length, bottom):
    profile = s3d.poly(
        [
            (x + d / 2, z),
            s3d.arc(center=(x, z), r=d / 2, start=0, end=240),
            (x + d / 2 - d * 0.3, bottom),
            (x + d / 2, bottom),
        ]
    )
    ob = s3d.extrude("knuckle", profile, length, both=True)
    s3d.hole(ob, 3, on=(x, z))
    return s3d.at(ob, rx=90)


def pull_handle(name, width=98.78, height=34.75, diameter=7.94, bore_d=4.17, bore_depth=12.7):
    half = 44.45
    end_y = 16.92
    bore_y = 10.57
    bottom_y = -12.43
    radius = diameter / 2
    bend_x = half - radius
    bend_y = bottom_y + radius
    path = [
        (-half, end_y, 0),
        (-half, bend_y, 0),
        (-bend_x, bottom_y, 0),
        (bend_x, bottom_y, 0),
        (half, bend_y, 0),
        (half, end_y, 0),
    ]
    grab = s3d.wire(name, path, diameter, fillet=radius)
    s3d.hole(
        grab,
        bore_d,
        on=[s3d.Frame((-half, bore_y, 0), normal=(0, 1, 0)), s3d.Frame((half, bore_y, 0), normal=(0, 1, 0))],
        depth=bore_depth,
    )
    return grab
