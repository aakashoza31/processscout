import sand3d as s3d


def storage_chest():
    part_c = part_c_body()
    part_a_body = lid(part_c, "part_a_body", x=-306, y=0.95, z=458.05, ry=90)
    return s3d.assembly("storage_chest", part_c, part_a_body)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_body = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lid_body, frame, kind="continuous")
    return lid_body


def part_c_body():
    cross_rail_1 = s3d.transform(block("cross_rail_1", 40, 344, 8), x=-572, y=-0.05, z=446.05)
    cross_rail_2 = s3d.transform(block("cross_rail_2", 40, 344, 8), x=0, y=-0.05, z=454.05)
    corner_post_1 = s3d.transform(corner_post("corner_post_1"), x=-592, y=171.95, z=229.05, rz=90)
    cross_rail_3 = s3d.transform(block("cross_rail_3", 40, 344, 8), x=20, y=-0.05, z=446.05)
    corner_post_2 = s3d.transform(corner_post("corner_post_2"), x=-592, y=-172.05, z=229.05, rz=180)
    bottom_panel = s3d.transform(block("bottom_panel", 1200, 360, 8), x=0, y=-0.05, z=4.05)
    lid_panel_2 = s3d.transform(block("lid_panel_2", 572, 171, 8), x=-306, y=86.45, z=454.05)
    end_panel_1 = s3d.transform(block("end_panel_1", 8, 344, 450), x=-596, y=-0.05, z=233.05)
    side_panel_1 = s3d.transform(block("side_panel_1", 1200, 8, 450), x=0, y=175.95, z=233.05)
    end_panel_2 = s3d.transform(block("end_panel_2", 8, 344, 450), x=596, y=-0.05, z=233.05)
    cross_rail_4 = s3d.transform(block("cross_rail_4", 40, 344, 8), x=-20, y=-0.05, z=446.05)
    cross_rail_5 = s3d.transform(block("cross_rail_5", 40, 344, 8), x=572, y=-0.05, z=446.05)
    side_panel_2 = s3d.transform(block("side_panel_2", 1200, 8, 450), x=0, y=-176.05, z=233.05)
    corner_post_3 = s3d.transform(corner_post("corner_post_3"), x=592, y=171.95, z=229.05)
    corner_post_4 = s3d.transform(corner_post("corner_post_4"), x=592, y=-172.05, z=229.05, rz=-90)
    return s3d.group(
        "part_c_body",
        cross_rail_1,
        cross_rail_2,
        corner_post_1,
        cross_rail_3,
        corner_post_2,
        bottom_panel,
        lid_panel_2,
        end_panel_1,
        side_panel_1,
        end_panel_2,
        cross_rail_4,
        cross_rail_5,
        side_panel_2,
        corner_post_3,
        corner_post_4,
    )


def part_a_body(name):
    piece = s3d.transform(block(f"{name}_piece", 572, 171, 8), x=4, y=-85.5, ry=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def corner_post(name, w=20, d=20, h=458):
    t = w / 10
    outline = s3d.poly(
        [
            (-w / 2, d / 2 - t),
            (w / 2 - t, d / 2 - t),
            (w / 2 - t, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, outline, h, both=True)
