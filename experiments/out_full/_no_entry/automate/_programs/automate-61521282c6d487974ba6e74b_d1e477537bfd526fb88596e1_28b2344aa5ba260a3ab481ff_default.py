import sand3d as s3d


def swing_gate():
    part_a = part_a_body()
    gate_arm = arm(part_a, "gate_arm", x=63.84, y=223.71, z=25.4)
    return s3d.assembly("swing_gate", part_a, gate_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gate_arm = s3d.at(gate_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", gate_arm, frame, kind="continuous")
    return gate_arm


def part_a_body():
    u_channel_piece = u_channel("part_a_body_piece")
    s3d.transform(u_channel_piece, x=-0.04, y=-0.02, z=12.7, rz=89.9)
    return s3d.group("part_a_body", u_channel_piece)


def gate_arm_body(name):
    gate_arm_piece = swing_bar(f"{name}_piece")
    s3d.transform(gate_arm_piece, x=-19.05, y=-219.08, z=-12.7, rz=90)
    return s3d.group(name, gate_arm_piece)


def u_channel(name, w=457.2, d=136.53, t=25.4, hole_d=6.35):
    half_w = w / 2
    half_d = d / 2
    rail = 9.525
    span = d - rail
    base_y = half_d - rail / 2
    side_y = -rail / 2
    tab_w = 19.05
    tab_y = -39.685
    body = s3d.at(s3d.extrude("base", s3d.rect(w, rail), t, both=True), y=base_y)
    side = s3d.at(s3d.extrude("side", s3d.rect(rail, span), t, both=True), x=half_w - rail / 2, y=side_y)
    other_side = s3d.transform(s3d.copy(side), mirror="x")
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(tab_w, 19.05), t, both=True),
        x=half_w - rail - tab_w / 2,
        y=tab_y,
    )
    other_tab = s3d.transform(s3d.copy(tab), mirror="x")
    s3d.join(body, side, other_side, tab, other_tab)
    s3d.hole(body, hole_d, on=(223.84, -63.49))
    return body


def swing_bar(name, length=447.68, width=47.63, thickness=25.4):
    main_length = length - 2 * 19.05 - 6.35
    main_width = width - 9.525
    lower_offset = -width / 2 + 9.525
    bar = s3d.at(s3d.extrude(name, s3d.rect(main_length, main_width), thickness, both=True), y=4.76)
    left = s3d.at(
        s3d.extrude("left_tab", s3d.rect(19.05, 9.525), thickness, both=True),
        x=-length / 2 + 19.05 / 2,
        y=lower_offset,
    )
    right_neck = s3d.at(
        s3d.extrude("right_neck", s3d.rect(6.35, 9.525), thickness, both=True),
        x=length / 2 - 19.05 - 6.35 / 2,
        y=lower_offset,
    )
    end = s3d.at(
        s3d.extrude("end_tab", s3d.rect(19.05, 9.525), thickness / 2, both=True),
        x=length / 2 - 19.05 / 2,
        y=lower_offset,
        z=-thickness / 4,
    )
    s3d.join(bar, left, right_neck, end)
    s3d.hole(bar, 6.35, on=(length / 2 - 4.76, -19.05), depth=thickness)
    return bar
