import sand3d as s3d


def four_tier_shelf():
    right_upper_rod = right_upper_rod_body()
    top_shelf = shelf(right_upper_rod, "top_shelf", x=279.38, y=0.04, z=25.35, rz=-180)
    left_top_rod = rod(top_shelf, "left_top_rod", x=558.8, rx=-180)
    upper_middle = shelf_section(left_top_rod, "upper_middle", z=-317.5, rz=-180)
    lower_middle = shelf_section(
        upper_middle.left_rod,
        "lower_middle",
        z=-317.5,
        left_rod_range=(0, 22.7),
        left_rod_z=-22.7,
        right_rod_range=(0, 22.7),
        right_rod_z=-22.7,
    )
    bottom = shelf_section(lower_middle.left_rod, "bottom", z=-317.5)
    return s3d.assembly("four_tier_shelf", right_upper_rod, top_shelf, left_top_rod, upper_middle, lower_middle, bottom)


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_obj = s3d.at(shelf_body(name), on=frame)
    s3d.joint(f"{name}_slide", shelf_obj, frame, kind="prismatic", range=(0, 317.5))
    return shelf_obj


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_obj = s3d.at(rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", rod_obj, frame, kind="prismatic", range=(0, 25.4))
    return rod_obj


def shelf_section(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    left_rod_z=-25.4,
    left_rod_range=(0, 25.4),
    right_rod_z=-25.4,
    right_rod_range=(0, 25.4),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_obj = s3d.at(shelf_body(f"{stem}_shelf"), on=frame)
    s3d.joint(f"{stem}_shelf_slide", shelf_obj, frame, kind="prismatic", range=(0, 317.5))
    left_frame = s3d.local(shelf_obj, 0, 0, left_rod_z, 0, 0, 0)
    left_obj = s3d.at(rod_body(f"{stem}_left_rod"), on=left_frame)
    s3d.joint(f"{stem}_left_rod_slide", left_obj, left_frame, kind="prismatic", range=left_rod_range)
    right_frame = s3d.local(shelf_obj, 558.8, 0, right_rod_z, 0, 0, 0)
    right_obj = s3d.at(rod_body(f"{stem}_right_rod"), on=right_frame)
    s3d.joint(f"{stem}_right_rod_slide", right_obj, right_frame, kind="prismatic", range=right_rod_range)
    return s3d.assembly(stem, shelf_obj, left_obj, right_obj, shelf=shelf_obj, left_rod=left_obj, right_rod=right_obj)


def right_upper_rod_body():
    piece = support_rod("support_rod_1")
    s3d.transform(piece, x=279.38, y=0.04, z=184.1)
    return s3d.group("right_upper_rod", piece)


def shelf_body(name):
    piece = shelf_board(f"{name}_piece")
    s3d.transform(piece, x=279.4, z=-12.7)
    return s3d.group(name, piece)


def rod_body(name):
    piece = support_rod(f"{name}_piece")
    s3d.transform(piece, z=-158.75)
    return s3d.group(name, piece)


def support_rod(name):
    ob = s3d.extrude(name, s3d.circle(21.34), 317.5, both=True)
    s3d.hole(ob, 18.57)
    return s3d.at(ob)


def shelf_board(name, w=711.2, d=234.95, t=25.4):
    board = s3d.extrude(name, s3d.rect(w, d, r=50.8), t, both=True)
    s3d.hole(board, 21.34, on=s3d.grid(2, 1, 558.8))
    return board
