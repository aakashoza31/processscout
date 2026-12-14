import sand3d as s3d


def swing_gate():
    part_d = part_d_body()
    gate_leaf = door_leaf(part_d, "gate_leaf", x=-229.5, y=450.2, z=1930)
    return s3d.assembly("swing_gate", part_d, gate_leaf)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gate_leaf = s3d.at(gate_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", gate_leaf, frame, kind="continuous")
    return gate_leaf


def part_d_body():
    hinge_pin_piece = s3d.transform(hinge_pin("part_d_hinge_pin"), x=-229.5, y=460.2, z=1912.5)
    support_post_piece = s3d.transform(block("part_d_support_post", 500, 280, 2000), x=0.5, y=615.2, z=1000)
    return s3d.group("part_d_body", hinge_pin_piece, support_post_piece)


def gate_leaf_body(name):
    gate_panel_piece = s3d.transform(block(f"{name}_gate_panel", 1200, 50, 2000), x=109.1, y=-610.33, z=-930, rz=-79.86)
    hinge_socket_piece = s3d.transform(hinge_socket(f"{name}_hinge_socket"), x=1.32, y=-7.38, z=17.5, rx=180, rz=10.14)
    return s3d.group(name, gate_panel_piece, hinge_socket_piece)


def block(name, sx=1200, sy=50, sz=2000):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def hinge_socket(name, w=10, d=25, h=35, outer_d=10, bore_d=5, barrel_h=25):
    base_h = h - barrel_h
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h, both=True), z=-barrel_h / 2)
    barrel_y = -d / 2 + outer_d / 2
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(outer_d), barrel_h, both=True), y=barrel_y, z=5)
    s3d.join(base, barrel)
    s3d.hole(base, bore_d, depth=barrel_h, on=s3d.bbox(base, "+Z").move(y=barrel_y))
    return base


def hinge_pin(name, width=10, length=30, height=35):
    shaft_d = width
    foot_h = height - 25
    foot_length = length - shaft_d + shaft_d / 2
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(width, foot_length), foot_h, both=True),
        y=length / 2 - foot_length / 2,
        z=-height / 2 + foot_h / 2,
    )
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), height, both=True), y=-length / 2 + shaft_d / 2)
    return s3d.join(foot, shaft)
