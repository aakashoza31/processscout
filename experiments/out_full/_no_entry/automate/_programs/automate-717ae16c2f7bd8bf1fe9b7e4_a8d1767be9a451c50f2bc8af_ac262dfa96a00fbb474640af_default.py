import sand3d as s3d


def floor_hatch():
    floor_structure = floor_structure_body()
    left_hatch_leaf = hatch_leaf(floor_structure, "left_hatch_leaf", x=408, y=-28.3, z=181.8, rx=90, ry=68)
    right_hatch_leaf = hatch_leaf(
        floor_structure,
        "right_hatch_leaf",
        x=71.95,
        y=3.32,
        z=207.86,
        rx=-90,
        ry=53.26,
        rz=-180,
        piece_rz=126.61,
        piece_x=5.96,
        piece_y=-8.03,
    )
    return s3d.assembly("floor_hatch", floor_structure, left_hatch_leaf, right_hatch_leaf)


def hatch_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-250, piece_y=25, piece_rz=180):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leaf = s3d.at(hatch_leaf_body(name, x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", leaf, frame, kind="continuous")
    return leaf


def floor_structure_body():
    hinge_leaf_1 = s3d.transform(hinge_leaf("hinge_leaf_1"), x=140.73, y=5.32, z=300.02, ry=-53.26)
    floor_board_piece = s3d.transform(floor_board("floor_board"), x=108, y=-15.8, z=172.8)
    hinge_leaf_2 = s3d.transform(hinge_leaf("hinge_leaf_2"), x=-329.07, y=-9.3, z=34.01, ry=5.81)
    hinge_leaf_3 = s3d.transform(hinge_leaf("hinge_leaf_3"), x=-52.02, y=-5.3, z=72.8, ry=30.92)
    return s3d.group("floor_structure", hinge_leaf_1, floor_board_piece, hinge_leaf_2, hinge_leaf_3)


def hatch_leaf_body(name, x=-250, y=25, rz=180):
    piece = s3d.transform(hatch_panel(f"{name}_piece"), x=x, y=y, z=-12.5, rx=90, rz=rz)
    return s3d.group(name, piece)


def hinge_leaf(name, length=250, thickness=4, height=20, bore_d=8, end_pitch=115):
    leaf = s3d.extrude(name, s3d.rect(length, height), thickness)
    leaf = s3d.at(leaf, z=-thickness / 2)
    s3d.hole(leaf, bore_d, on=s3d.grid(3, 1, end_pitch))
    leaf = s3d.at(leaf, rx=90)
    return s3d.at(leaf, y=2, z=0)


def hatch_panel(name, length=500, depth=25, height=50):
    panel = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    drill_holes(panel, depth)
    return panel


def drill_holes(panel, depth, bore=8, pitch=115):
    face = s3d.Frame(origin=(0, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(panel, bore, on=s3d.grid(3, 1, pitch, on=face))
    s3d.hole(panel, bore, on=[face.move(x=-105), face.move(x=-220)])


def floor_board(name):
    return s3d.extrude(name, s3d.rect(600.0, 25.0), 18.0, both=True)
