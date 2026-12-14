import sand3d as s3d


def folding_workbench():
    part_a = part_a_body()
    left_support_linkage = support_linkage(part_a, "left_support_linkage", x=-678, y=315, z=752)
    right_support_linkage = support_linkage(
        part_a,
        "right_support_linkage",
        x=714,
        y=315,
        z=752,
        rx=-180,
        piece_folding_support_arm_x=27,
        piece_folding_support_arm_y=315,
        piece_folding_support_arm_z=27,
        piece_short_hinge_link_x=27,
        piece_short_hinge_link_y=657,
        piece_short_hinge_link_z=133,
    )
    worktop_panel = panel(part_a, "worktop_panel", x=18, y=293, z=372, ry=-90)
    return s3d.assembly("folding_workbench", part_a, left_support_linkage, right_support_linkage, worktop_panel)


def support_linkage(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_short_hinge_link_x=-27,
    piece_short_hinge_link_y=-657,
    piece_short_hinge_link_z=-133,
    piece_folding_support_arm_x=-27,
    piece_folding_support_arm_y=-315,
    piece_folding_support_arm_z=-27,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support = s3d.at(
        support_linkage_body(
            name,
            short_hinge_link_x=piece_short_hinge_link_x,
            short_hinge_link_y=piece_short_hinge_link_y,
            short_hinge_link_z=piece_short_hinge_link_z,
            folding_support_arm_x=piece_folding_support_arm_x,
            folding_support_arm_y=piece_folding_support_arm_y,
            folding_support_arm_z=piece_folding_support_arm_z,
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", support, frame, kind="continuous")
    return support


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel_body = s3d.at(worktop_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", panel_body, frame, kind="continuous")
    return panel_body


def part_a_body():
    back_panel_piece = s3d.transform(block("back_panel", sx=1500, sy=22, sz=510), x=18, y=304, z=627)
    end_support_block_1 = s3d.transform(block("end_support_block_1", sx=54, sy=54, sz=510), x=741, y=342, z=627)
    top_trim_rail_piece = s3d.transform(block("top_trim_rail", sx=1500, sy=76, sz=20), x=18, y=331, z=892)
    cross_support_rail_1 = s3d.transform(
        block("cross_support_rail_1", sx=54, sy=54, sz=1392), x=18, y=342, z=745, ry=90
    )
    cross_support_rail_2 = s3d.transform(
        block("cross_support_rail_2", sx=54, sy=54, sz=1392), x=-18, y=-260, z=293, ry=90
    )
    end_support_block_2 = s3d.transform(block("end_support_block_2", sx=54, sy=54, sz=510), x=-705, y=342, z=627)
    apron_piece = s3d.transform(curved_front_apron("curved_front_apron"), x=-18, y=-297, z=160)
    return s3d.group(
        "part_a_body",
        back_panel_piece,
        end_support_block_1,
        top_trim_rail_piece,
        cross_support_rail_1,
        cross_support_rail_2,
        end_support_block_2,
        apron_piece,
    )


def support_linkage_body(
    name,
    short_hinge_link_x=-27,
    short_hinge_link_y=-657,
    short_hinge_link_z=-133,
    folding_support_arm_x=-27,
    folding_support_arm_y=-315,
    folding_support_arm_z=-27,
):
    short_hinge_link_piece = s3d.transform(
        block(f"{name}_short_hinge_link", sx=54, sy=54, sz=266),
        x=short_hinge_link_x,
        y=short_hinge_link_y,
        z=short_hinge_link_z,
    )
    folding_support_arm_piece = s3d.transform(
        block(f"{name}_folding_support_arm", sx=54, sy=54, sz=630),
        x=folding_support_arm_x,
        y=folding_support_arm_y,
        z=folding_support_arm_z,
        rx=90,
    )
    return s3d.group(name, short_hinge_link_piece, folding_support_arm_piece)


def worktop_panel_body(name):
    worktop_piece = s3d.transform(worktop(f"{name}_piece"), x=-11, y=-325, z=0, ry=90)
    return s3d.group(name, worktop_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def curved_front_apron(name, width=1500, thickness=20, height=320):
    half = width / 2
    top = height / 2
    bottom = -top
    outline = s3d.poly(
        [
            (-half, bottom),
            (-half, top),
            (half, top),
            (half, bottom),
            (half * 0.96, bottom),
            (half * 0.93, bottom * 0.10),
            (half * 0.88, bottom * 0.14),
            (half * 0.78, bottom * 0.20),
            (half * 0.62, bottom * 0.30),
            (half * 0.40, bottom * 0.43),
            (half * 0.20, bottom * 0.52),
            (0, bottom * 0.40),
            (-half * 0.20, bottom * 0.52),
            (-half * 0.40, bottom * 0.43),
            (-half * 0.62, bottom * 0.30),
            (-half * 0.78, bottom * 0.20),
            (-half * 0.88, bottom * 0.14),
            (-half * 0.93, bottom * 0.10),
            (-half * 0.96, bottom),
        ]
    )
    apron = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(apron, rx=90)


def worktop(name, w=1500, d=650, t=22):
    slab = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return slab
