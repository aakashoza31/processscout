import sand3d as s3d


def door_assembly():
    frame_ = frame_body()
    door_leaf = leaf(frame_, "door_leaf", x=-598.07, y=-9.8, z=924.04)
    return s3d.assembly("door_assembly", frame_, door_leaf, door_leaf=door_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door_leaf = s3d.at(door_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", door_leaf, frame, kind="continuous")
    return door_leaf


def frame_body():
    part = s3d.transform(part_a("frame_piece"), x=0, y=2.9, z=1000, rx=0, ry=0, rz=0)
    return s3d.group("frame", part)


def door_leaf_body(name):
    part = s3d.transform(door_panel(f"{name}_piece"), x=585.43, y=9.76, z=0, rx=0, ry=0, rz=-0.29)
    return s3d.group(name, part)


def part_a(name):
    width = 1500
    depth = 25.4
    height = 2000
    leg_inner = 598.07
    top_inner = 848.07
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-leg_inner, -height / 2),
            (-leg_inner, top_inner),
            (leg_inner, top_inner),
            (leg_inner, -height / 2),
            (width / 2, -height / 2),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    blank = s3d.extrude(name, outline, depth, both=True)
    return s3d.transform(blank, rx=90)


def door_panel(name):
    return s3d.extrude(name, s3d.rect(1170.74, 25.4), 1848.07, both=True)
