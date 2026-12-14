import sand3d as s3d
import math


def storage_chest():
    chest = chest_body()
    left_lid = lid(chest, "left_lid", x=247.71, y=-11.04, z=332.24, rx=-90)
    hinged_cover = cover(chest, "hinged_cover", x=47.71, y=178.96, z=450.24, ry=-90)
    right_lid = spinning_lid(chest, "right_lid", x=-152.29, y=-11.04, z=332.24, rx=-90)
    return s3d.assembly("storage_chest", chest, left_lid, hinged_cover, right_lid)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_lid = s3d.at(left_lid_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_lid, frame, kind="continuous")
    return left_lid


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_cover = s3d.at(hinged_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_cover, frame, kind="continuous")
    return hinged_cover


def spinning_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_lid = s3d.at(right_lid_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", right_lid, frame, kind="continuous")
    return right_lid


def chest_body():
    corner_post_1 = s3d.transform(block("corner_post_1", 15, 15, 110), x=230.21, y=-183.54, z=395.24)
    long_side_wall_1 = s3d.transform(block("long_side_wall_1", 400, 10, 110), x=47.71, y=173.96, z=395.24)
    corner_post_2 = s3d.transform(block("corner_post_2", 15, 15, 110), x=-134.79, y=161.46, z=395.24)
    long_side_wall_2 = s3d.transform(block("long_side_wall_2", 400, 10, 110), x=47.71, y=-196.04, z=395.24)
    end_wall_1 = s3d.transform(block("end_wall_1", 10, 360, 110), x=242.71, y=-11.04, z=395.24)
    corner_post_3 = s3d.transform(block("corner_post_3", 15, 15, 110), x=230.21, y=161.46, z=395.24)
    corner_post_4 = s3d.transform(block("corner_post_4", 15, 15, 110), x=-134.79, y=-183.54, z=395.24)
    chest_panel_2 = s3d.transform(block("chest_panel_2", 400, 380, 8), x=47.71, y=-11.04, z=336.24)
    end_wall_2 = s3d.transform(block("end_wall_2", 10, 360, 110), x=-147.29, y=-11.04, z=395.24)
    return s3d.group(
        "chest",
        corner_post_1,
        long_side_wall_1,
        corner_post_2,
        long_side_wall_2,
        end_wall_1,
        corner_post_3,
        corner_post_4,
        chest_panel_2,
        end_wall_2,
    )


def left_lid_body(name):
    piece = s3d.transform(left_hinged_panel(f"{name}_piece"), x=-127.61, y=116.14, z=0, rx=90, rz=-40.98)
    return s3d.group(name, piece)


def hinged_cover_body(name):
    chest_panel = s3d.transform(block(f"{name}_chest_panel", 400, 380, 8), x=187.76, y=-34.76, rz=73.8, ry=90)
    support_rail_1 = s3d.transform(block(f"{name}_support_rail_1", 400, 15, 15), x=9.29, y=5.11, ry=90, rz=-16.2)
    crossbar_1 = s3d.transform(block(f"{name}_crossbar_1", 15, 350, 15), x=184.55, y=-45.8, z=192.5, rz=73.8)
    crossbar_2 = s3d.transform(block(f"{name}_crossbar_2", 15, 350, 15), x=184.55, y=-45.8, z=-192.5, rz=73.8)
    support_rail_2 = s3d.transform(block(f"{name}_support_rail_2", 400, 15, 15), x=359.8, y=-96.71, ry=90, rz=-16.2)
    return s3d.group(name, chest_panel, support_rail_1, crossbar_1, crossbar_2, support_rail_2)


def right_lid_body(name):
    piece = s3d.transform(right_hinged_panel(f"{name}_piece"), x=-50.35, y=165.04, z=0, rx=90, rz=105.64)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def left_hinged_panel(name, w=345, h=380, t=8, web=50, opening=260, tip=60):
    x = w / 2
    y = h / 2
    inner_x = x - web
    mouth_y = opening / 2
    tip_y = tip / 2
    outline = s3d.poly(
        [(-x, y), (x, y), (x, -y), (-x, -y), (-x, -mouth_y), (inner_x, -tip_y), (inner_x, tip_y), (-x, mouth_y)]
    )
    return s3d.extrude(name, outline, t, both=True)


def right_hinged_panel(name, w=345, d=380, t=8):
    hinge = w * 50 / 345
    neck_x = -w / 2 + hinge
    tip_half = d * 25 / 380
    shoulder = tip_half + (w - hinge) * 0.337
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (neck_x, -d / 2),
            (neck_x, -shoulder),
            (w / 2, -tip_half),
            (w / 2, tip_half),
            (neck_x, shoulder),
            (neck_x, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, profile, t, both=True)
