import sand3d as s3d


def swinging_door():
    frame_ = frame_body()
    door = door_leaf(frame_, "door", x=37.47, y=5.37, z=0.01)
    return s3d.assembly("swinging_door", frame_, door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door = s3d.at(door_body(name), on=frame)
    s3d.joint(f"{name}_spin", door, frame, kind="continuous")
    return door


def frame_body():
    part = s3d.transform(part_b("frame_piece"), x=0.01, y=0.03, z=87.51, rz=0.52)
    return s3d.group("frame", part)


def door_body(name):
    piece = s3d.transform(door_panel(f"{name}_piece"), x=-37, y=-5, z=82.5)
    return s3d.group(name, piece)


def door_panel(name):
    return s3d.extrude(name, s3d.rect(74.0, 10.0), 165.0, both=True)


def part_b(name, width=95, depth=10, height=175):
    upright = s3d.extrude("upright", s3d.rect(depth, depth), height - depth, both=True)
    left = s3d.at(s3d.copy(upright), x=-width / 2 + depth / 2, z=-depth / 2)
    right = s3d.at(upright, x=width / 2 - depth / 2, z=-depth / 2)
    top = s3d.at(s3d.extrude("top", s3d.rect(width, depth), depth, both=True), z=height / 2 - depth / 2)
    return s3d.join(left, right, top)
