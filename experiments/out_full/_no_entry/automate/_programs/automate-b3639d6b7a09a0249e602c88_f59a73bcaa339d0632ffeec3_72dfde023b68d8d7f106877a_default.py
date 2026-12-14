import sand3d as s3d


def adjustable_shelf():
    part_a = part_a_body()
    sliding_shelf = shelf(part_a, "sliding_shelf", x=-0.1, y=30.05, z=45, rx=-90, ry=-24.78)
    return s3d.assembly("adjustable_shelf", part_a, sliding_shelf)


def shelf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shelf = s3d.at(sliding_shelf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_shelf, frame, kind="prismatic", range=(-1.5, 1.5))
    return sliding_shelf


def part_a_body():
    shelf_board_1 = s3d.transform(shelf_board("shelf_board_1"), x=0.04, y=0.05, z=22.53, rx=90, ry=0, rz=0)
    shelf_board_2 = s3d.transform(shelf_board("shelf_board_2"), x=-0.1, y=0.05, z=0.75, rx=90, ry=0, rz=0)
    side_panel_1 = s3d.transform(side_panel("side_panel_1"), x=-0.1, y=-30.7, z=24, rx=0, ry=0, rz=0)
    side_panel_2 = s3d.transform(side_panel("side_panel_2"), x=-0.1, y=30.8, z=24, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", shelf_board_1, shelf_board_2, side_panel_1, side_panel_2)


def sliding_shelf_body(name):
    piece = s3d.transform(shelf_board(f"{name}_piece"), x=0, y=0.75, z=-30, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def shelf_board(name):
    return s3d.extrude(name, s3d.rect(13.0, 1.5), 60.0, both=True)


def side_panel(name, w=13, t=1.5, h=48):
    top_drop = w * 0.46
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2 - top_drop)])
    panel = s3d.extrude(name, outline, t, both=True)
    return s3d.at(panel, rx=90)
