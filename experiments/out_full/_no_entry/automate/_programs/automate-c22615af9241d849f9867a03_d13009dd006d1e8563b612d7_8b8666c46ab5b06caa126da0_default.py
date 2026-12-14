import sand3d as s3d


def storage_cabinet():
    part_a = part_a_body()
    drawer_carriage = drawer(part_a, "drawer_carriage", x=624.97, y=0.02, z=964.98, ry=90)
    return s3d.assembly("storage_cabinet", part_a, drawer_carriage)


def drawer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drawer_carriage = s3d.at(drawer_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", drawer_carriage, frame, kind="prismatic", range=(-550, 0))
    return drawer_carriage


def part_a_body():
    drawer_box_1 = s3d.transform(drawer_box("drawer_box_1"), x=-180.02, y=0.02, z=714.98, rz=90)
    drawer_pull_1 = s3d.transform(block("drawer_pull_1", 1200, 8, 20), x=95.97, y=0.02, z=839.98, rz=90)
    drawer_box_2 = s3d.transform(drawer_box("drawer_box_2"), x=-176.74, y=0.02, z=464.98, rz=90)
    cabinet_top = s3d.transform(block("cabinet_top", 1250, 750, 20), x=-250.03, y=0.02, z=1109.98, rz=90)
    drawer_pull_2 = s3d.transform(block("drawer_pull_2", 1200, 8, 20), x=95.97, y=0.02, z=1089.98, rz=90)
    cabinet_side_1 = s3d.transform(block("cabinet_side_1", 700, 10, 1100), x=-250.03, y=-604.98, z=549.98)
    drawer_pull_3 = s3d.transform(block("drawer_pull_3", 1200, 8, 20), x=95.97, y=0.02, z=89.98, rz=90)
    cabinet_side_2 = s3d.transform(block("cabinet_side_2", 700, 10, 1100), x=-250.03, y=605.02, z=549.98)
    drawer_pull_4 = s3d.transform(block("drawer_pull_4", 1200, 8, 20), x=-596.03, y=0.02, z=89.98, rz=90)
    drawer_pull_5 = s3d.transform(block("drawer_pull_5", 1200, 8, 20), x=95.97, y=0.02, z=589.98, rz=90)
    drawer_pull_6 = s3d.transform(block("drawer_pull_6", 1200, 8, 20), x=95.97, y=0.02, z=339.98, rz=90)
    drawer_pull_7 = s3d.transform(block("drawer_pull_7", 1200, 8, 20), x=-596.03, y=0.02, z=1089.98, rz=90)
    drawer_box_4 = s3d.transform(drawer_box("drawer_box_4"), x=-185.8, y=0.02, z=214.98, rz=90)
    return s3d.group(
        "part_a_body",
        drawer_box_1,
        drawer_pull_1,
        drawer_box_2,
        cabinet_top,
        drawer_pull_2,
        cabinet_side_1,
        drawer_pull_3,
        cabinet_side_2,
        drawer_pull_4,
        drawer_pull_5,
        drawer_pull_6,
        drawer_pull_7,
        drawer_box_4,
    )


def drawer_carriage_body(name):
    piece = s3d.transform(drawer_box(f"{name}_piece"), z=-350, rx=-90, rz=90)
    return s3d.group(name, piece)


def drawer_box(name, w=1220, d=700, h=240):
    wall_x = 5
    wall_y = 10
    floor = 10
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.extrude("drawer_cavity", s3d.rect(w - 2 * wall_x, d - 2 * wall_y), h - floor, both=True)
    cavity = s3d.at(cavity, z=floor / 2)
    outer = s3d.cut(outer, cavity)
    return outer


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
