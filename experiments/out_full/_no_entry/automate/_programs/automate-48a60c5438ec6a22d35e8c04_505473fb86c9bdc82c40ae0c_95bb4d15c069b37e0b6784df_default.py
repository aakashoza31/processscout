import sand3d as s3d


def sliding_wardrobe():
    part_a = part_a_body()
    right_door = door_leaf(
        part_a, "right_door", x=815.81, y=-239.7, z=2387.65, rx=90, rz=90, piece_rz=90, piece_x=-22.22, piece_y=-1189.04
    )
    middle_door = door_leaf(part_a, "middle_door", x=37.63, y=-341.3, z=2387.65, ry=90, range=(-1876, 1800.7))
    left_door = door_leaf(part_a, "left_door", x=-1740.24, y=-341.3, z=2387.65, ry=90, range=(-98.1, 3578.6))
    far_right_door = door_leaf(part_a, "far_right_door", x=1723.02, y=-341.3, z=2387.65, ry=90, range=(-3561.4, 115.3))
    inner_left_door = door_leaf(
        part_a,
        "inner_left_door",
        x=-817.31,
        y=-239.7,
        z=2387.65,
        rx=90,
        rz=90,
        piece_rz=90,
        piece_x=-22.22,
        piece_y=-1189.04,
        range=(-1021.1, 2655.6),
    )
    return s3d.assembly("sliding_wardrobe", part_a, right_door, middle_door, left_door, far_right_door, inner_left_door)


def door_leaf(
    parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=1189.04, piece_y=22.23, piece_rz=0, range=(-2654.2, 1022.5)
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door = s3d.at(door_body(name, x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", door, frame, kind="prismatic", range=range)
    return door


def part_a_body():
    wardrobe_carcass_piece = s3d.at(wardrobe_carcass("part_a_body_piece"), x=-0.03, y=0.03, z=1219.23)
    return s3d.group("part_a_body", wardrobe_carcass_piece)


def door_body(name, x=1189.04, y=22.23, rz=0):
    piece = s3d.transform(sliding_door(f"{name}_piece"), x=x, y=y, z=0, rx=0, ry=90, rz=rz)
    return s3d.group(name, piece)


def wardrobe_carcass(
    name,
    w=4622.85,
    d=758.85,
    h=2438.45,
    skin=0.0254,
    stile=88.9,
    board=19.05,
    head_depth=139.7,
    head_height=50.8,
    drop=63.5,
):
    carcass = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    carcass = s3d.shell(carcass, skin, open="-Y")
    head = s3d.at(
        s3d.extrude("head", s3d.rect(w, head_depth), head_height),
        y=-d / 2 + head_depth / 2,
        z=h / 2 - head_height,
    )
    lip = s3d.at(
        s3d.extrude("lip", s3d.rect(w, board), drop),
        y=-d / 2 + board * 1.5,
        z=h / 2 - head_height - drop,
    )
    post = s3d.at(
        s3d.extrude("stile", s3d.rect(stile, board), h - head_height),
        x=-w / 2 + stile / 2,
        y=-d / 2 + board * 1.5,
        z=-h / 2,
    )
    twin = s3d.transform(s3d.copy(post), mirror="x")
    return s3d.join(carcass, head, lip, post, twin)


def sliding_door(name):
    return s3d.extrude(name, s3d.rect(946.15, 44.45), 2378.08, both=True)
