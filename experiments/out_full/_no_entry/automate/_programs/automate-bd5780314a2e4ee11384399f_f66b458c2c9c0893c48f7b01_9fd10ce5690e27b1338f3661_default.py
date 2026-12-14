import sand3d as s3d


def folding_panel_assembly():
    main_panel = main_panel_body()
    left_panel = wing(main_panel, "left_panel", x=94.89, y=224.02, z=327.21, rx=-94.58, ry=70.27, rz=-59.34)
    right_panel = wing(main_panel, "right_panel", x=-196.53, y=122.86, z=628.28, rx=-83.86, ry=-75.41, rz=119.02)
    left_flap = flap(left_panel, "left_flap", y=-304.8, z=-152.4, rz=87.46)
    left_end_panel = flap(left_panel, "left_end_panel", y=-152.4, rx=-90, ry=5)
    right_flap = flap(right_panel, "right_flap", y=-152.4, z=-304.8, rx=90, ry=6.07)
    return s3d.assembly(
        "folding_panel_assembly", main_panel, left_panel, right_panel, left_flap, left_end_panel, right_flap
    )


def wing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def flap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(rectangular_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def main_panel_body():
    perforated_panel_1 = s3d.transform(
        perforated_panel("main_panel_piece"), x=-51.69, y=174.67, z=477.31, rx=-16.02, ry=1.55, rz=34.97
    )
    rectangular_panel_2 = s3d.transform(rectangular_panel("main_panel_rectangular_panel"), x=-268.13, y=1.4, z=152.45)
    return s3d.group("main_panel", perforated_panel_1, rectangular_panel_2)


def panel_body(name):
    piece = s3d.transform(perforated_panel(f"{name}_piece"), x=1.59, y=-152.4, z=-152.4, rz=90)
    return s3d.group(name, piece)


def rectangular_panel_body(name):
    piece = s3d.transform(rectangular_panel(f"{name}_piece"), x=-76.2, y=-1.59)
    return s3d.group(name, piece)


def perforated_panel(name, width=304.8, thickness=3.175, bore_d=115.74):
    panel = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(panel, bore_d)
    return s3d.at(panel, rx=90)


def rectangular_panel(name):
    return s3d.extrude(name, s3d.rect(152.4, 3.18), 304.8, both=True)
