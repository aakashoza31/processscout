import sand3d as s3d


def folding_mount():
    center_panel = center_panel_body()
    cross_panel = folding_bracket(
        center_panel,
        "cross_panel",
        x=-2.86,
        y=9.6,
        z=42.89,
        rx=-90,
        ry=1.38,
        rz=-180,
        piece_rx=90,
        piece_rz=-90,
        piece_y=1.74,
    )
    upper_panel = folding_bracket(
        cross_panel,
        "upper_panel",
        x=-0.72,
        y=39.64,
        z=38.5,
        rx=90,
        rz=-135.69,
        piece_ry=-45.69,
        piece_x=25.95,
        piece_z=27.63,
    )
    side_panel = folding_bracket(
        cross_panel, "side_panel", y=-37.9, z=38, rx=-90, piece_ry=22.73, piece_x=34.27, piece_z=-16.29
    )
    return s3d.assembly("folding_mount", center_panel, cross_panel, upper_panel, side_panel)


def center_panel_body():
    slotted_panel_1 = slotted_panel("slotted_panel_1")
    slotted_panel_1 = s3d.transform(slotted_panel_1, x=-28.82, y=37.23, z=42.76, rx=-90.99, ry=0.97, rz=134.3)
    return s3d.group("center_panel", slotted_panel_1)


def folding_bracket(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=0.01,
    piece_y=0.5,
    piece_z=38,
    piece_rx=180,
    piece_ry=0,
    piece_rz=0,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_body = s3d.at(
        panel_body(name, x=piece_x, y=piece_y, z=piece_z, rx=piece_rx, ry=piece_ry, rz=piece_rz), on=frame
    )
    s3d.joint(f"{name}_spin", bracket_body, frame, kind="continuous")
    return bracket_body


def panel_body(name, x=0.01, y=0.5, z=38, rx=180, ry=0, rz=0):
    piece = slotted_panel(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def slotted_panel(name, w=79.27, d=76, t=5.01, bore=12.7, pitch=38.24, span=47.16):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    slot_length = span + bore
    profile = s3d.slot(slot_length, bore)
    left = s3d.local(plate, x=-17.4, y=-1.245, z=t / 2, rz=90)
    right = s3d.local(plate, x=20.84, y=-1.6, z=t / 2, rz=90)
    s3d.pocket(plate, profile, on=[left, right])
    return plate
