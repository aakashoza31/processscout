import sand3d as s3d


def folding_partition():
    hinge_support = hinge_support_body()
    part_c_body = main_panel(hinge_support, "part_c_body", x=-174.36, y=-530.04, z=6.19, rx=-90)
    part_d_body = folding_panel(part_c_body, "part_d_body", x=16.31, y=-412.71, rz=-47.31)
    return s3d.assembly("folding_partition", hinge_support, part_c_body, part_d_body)


def main_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_c_body = s3d.at(part_c_body_body(f"{name}") if False else part_c_body_function(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_c_body, frame, kind="continuous")
    return part_c_body


def folding_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_d_body = s3d.at(part_d_body_function(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_d_body, frame, kind="continuous")
    return part_d_body


def hinge_support_body():
    hinge_pin_leaf_1 = s3d.transform(hinge_pin_leaf("hinge_pin_leaf_1"), x=-162.36, y=-25.04, z=6.19)
    hinge_pin_leaf_3 = s3d.transform(hinge_pin_leaf("hinge_pin_leaf_3"), x=-162.36, y=474.96, z=6.19)
    hinge_socket_leaf_3 = s3d.transform(
        hinge_socket_leaf("hinge_socket_leaf_3"), x=-173.98, y=474.96, z=18.18, rx=180, ry=-88.15
    )
    hinge_pin_leaf_4 = s3d.transform(
        hinge_pin_leaf("hinge_pin_leaf_4"), x=-158.44, y=484.96, z=406.9, rx=180, ry=88.15, rz=180
    )
    hinge_socket_leaf_4 = s3d.transform(
        hinge_socket_leaf("hinge_socket_leaf_4"), x=-173.98, y=-25.04, z=18.18, rx=180, ry=-88.15
    )
    hinge_pin_leaf_5 = s3d.transform(
        hinge_pin_leaf("hinge_pin_leaf_5"), x=-158.44, y=-15.04, z=406.9, rx=180, ry=88.15, rz=180
    )
    hinge_socket_leaf_5 = s3d.transform(
        hinge_socket_leaf("hinge_socket_leaf_5"), x=-149.91, y=-15.04, z=427.72, rx=180, ry=-47.31
    )
    hinge_socket_leaf_6 = s3d.transform(
        hinge_socket_leaf("hinge_socket_leaf_6"), x=-149.91, y=484.96, z=427.72, rx=180, ry=-47.31
    )
    hinge_pin_leaf_6 = s3d.transform(hinge_pin_leaf("hinge_pin_leaf_6"), x=-162.36, y=-525.04, z=6.19)
    return s3d.group(
        "hinge_support",
        hinge_pin_leaf_1,
        hinge_pin_leaf_3,
        hinge_socket_leaf_3,
        hinge_pin_leaf_4,
        hinge_socket_leaf_4,
        hinge_pin_leaf_5,
        hinge_socket_leaf_5,
        hinge_socket_leaf_6,
        hinge_pin_leaf_6,
    )


def part_c_body_function(name):
    pin = s3d.transform(hinge_pin_leaf(f"{name}_hinge_pin_leaf"), x=15.93, y=-400.71, z=15, rx=90, rz=91.85)
    socket = s3d.transform(hinge_socket_leaf(f"{name}_hinge_socket_leaf"), x=0.39, y=-11.99, z=5, rx=-90, rz=-88.15)
    panel = s3d.transform(block(f"{name}_part_c", 1500, 3, 400), x=2.14, y=-206.06, z=530, ry=90, rz=-88.15)
    return s3d.group(name, pin, socket, panel)


def part_d_body_function(name):
    socket = s3d.transform(hinge_socket_leaf(f"{name}_hinge_socket_leaf"), x=12, z=15, rx=-90)
    panel = s3d.transform(block(f"{name}_part_d", 1500, 3, 500), x=256.02, y=-7.5, z=530, ry=90)
    return s3d.group(name, socket, panel)


def hinge_pin_leaf(name, w=36, d=50, t=2, knuckle_d=12, pin_d=8, pitch=20, root_x=-5, hole_d=7, hole_pitch=24):
    axis_x = -w / 2 + knuckle_d / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(w / 2 - root_x, d), t, both=True), x=(w / 2 + root_x) / 2, z=-(knuckle_d - t) / 2
    )
    tabs = s3d.at(
        s3d.extrude("roots", s3d.rect(root_x - axis_x, pitch / 2), t, both=True),
        on=s3d.grid(1, 3, 0, pitch),
        x=(axis_x + root_x) / 2,
        z=-(knuckle_d - t) / 2,
    )
    s3d.join(leaf, tabs, make_barrels(knuckle_d, pin_d, pitch, axis_x))
    hole_leaf(leaf, hole_d, w, pitch, hole_pitch)
    return leaf


def hole_leaf(leaf, diameter, width, pitch, hole_pitch):
    first = s3d.Frame((width / 2 - diameter, pitch / 4, 0))
    second = s3d.Frame((width / 2 - diameter - pitch / 2, pitch / 4 - hole_pitch / 2, 0))
    s3d.hole(leaf, diameter, on=s3d.grid(1, 2, 0, hole_pitch, on=first))
    s3d.hole(leaf, diameter, on=s3d.grid(1, 2, 0, hole_pitch, on=second))


def make_barrels(large_d, small_d, pitch, axis_x):
    large = s3d.at(
        s3d.extrude("knuckles", s3d.circle(large_d), pitch / 2, both=True), rx=90, x=axis_x, on=s3d.grid(1, 3, 0, pitch)
    )
    small = s3d.at(
        s3d.extrude("pin", s3d.circle(small_d), pitch / 2, both=True), rx=90, x=axis_x, on=s3d.grid(1, 2, 0, pitch)
    )
    return s3d.join(large[0], large[1:], small)


def hinge_socket_leaf(
    name,
    width=36,
    length=50,
    height=12,
    thickness=2,
    bore_d=8,
    hole_d=7,
    knuckle_length=10,
    knuckle_pitch=20,
    spine_x=-5.98,
):
    axis_x = -width / 2 + height / 2
    right_x = width / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(right_x - spine_x, length), thickness), x=(right_x + spine_x) / 2, z=-height / 2
    )
    plate = socket_tabs(plate, axis_x, spine_x, height, thickness, knuckle_length, knuckle_pitch, bore_d)
    mounting_holes(plate, hole_d, height, length)
    return plate


def socket_tabs(plate, axis_x, spine_x, diameter, thickness, length, pitch, bore):
    frames = s3d.grid(1, 2, 0, pitch)
    tab = s3d.extrude("tab", s3d.rect(spine_x - axis_x, length), thickness)
    tabs = s3d.at(tab, on=frames, x=(axis_x + spine_x) / 2, z=-diameter / 2)
    barrel = s3d.extrude("socket", s3d.circle(diameter), length, both=True)
    s3d.hole(barrel, bore)
    barrels = s3d.at(barrel, on=frames, x=axis_x, rx=90)
    return s3d.join(plate, tabs, barrels)


def mounting_holes(plate, diameter, height, length):
    first = s3d.Frame((height - 1, height / 2 - 1, 0))
    second = s3d.Frame((1, -height / 2 - 1, 0))
    s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, length - 2 * height - 2, on=first))
    s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, length - 2 * height - 2, on=second))


def block(name, sx=1500, sy=3, sz=400):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
