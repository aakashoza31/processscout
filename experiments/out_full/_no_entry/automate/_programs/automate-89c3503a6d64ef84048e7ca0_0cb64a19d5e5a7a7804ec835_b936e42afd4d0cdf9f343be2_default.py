import sand3d as s3d


def swing_gate():
    fixed_support = fixed_support_body()
    swinging_panel = gate_leaf(fixed_support, "swinging_panel", x=-10.38, y=-9.37, z=180)
    return s3d.assembly("swing_gate", fixed_support, swinging_panel)


def gate_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gate_panel_body = s3d.at(swinging_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", gate_panel_body, frame, kind="continuous")
    return gate_panel_body


def fixed_support_body():
    part_b_piece = s3d.transform(part_b("fixed_support_piece"), x=69.62, y=-9.37, z=100, rx=0, ry=0, rz=0)
    return s3d.group("fixed_support", part_b_piece)


def swinging_panel_body(name):
    piece = s3d.transform(gate_panel(f"{name}_piece"), x=-79.26, y=10.85, z=-90, rx=0, ry=0, rz=-7.8)
    return s3d.group(name, piece)


def gate_panel(name):
    return s3d.extrude(name, s3d.rect(160.0, 9.91), 180.0, both=True)


def part_b(name, width=200, depth=15.75, height=200):
    member = height - 180
    rail = s3d.extrude(name, s3d.rect(width, depth), member)
    rail = s3d.at(rail, z=height - member)
    leg = s3d.extrude("leg", s3d.rect(member, depth), height - member)
    left = s3d.at(s3d.copy(leg), x=-(width - member) / 2)
    right = s3d.at(leg, x=(width - member) / 2)
    s3d.join(rail, left, right)
    return s3d.transform(rail, z=-height / 2)
