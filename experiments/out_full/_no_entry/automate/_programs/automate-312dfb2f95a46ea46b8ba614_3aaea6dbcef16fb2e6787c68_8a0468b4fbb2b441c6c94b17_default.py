import sand3d as s3d


def cabinet():
    left_door = left_door_body()
    part_b_body = spinning_body(left_door, "part_b_body", x=-542.66, y=-126.46, z=914.42)
    right_door = door_leaf(part_b_body, "right_door", x=1193.95, y=246.83, rz=78.95)
    return s3d.assembly("cabinet", left_door, part_b_body, right_door)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_door = s3d.at(right_door_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", right_door, frame, kind="continuous")
    return right_door


def left_door_body():
    cabinet_door_1 = s3d.transform(cabinet_door("cabinet_door_1"), x=-552.19, y=-431.26, z=914.42, rz=90)
    return s3d.group("left_door", cabinet_door_1)


def part_b_body_body(name):
    part_b_body_piece = s3d.transform(cabinet_case(f"{name}_piece"), x=533.34, y=431.23, rz=11.68)
    return s3d.group(name, part_b_body_piece)


def right_door_body(name):
    right_door_piece = s3d.transform(cabinet_door(f"{name}_piece"), x=-304.8, y=-9.52)
    return s3d.group(name, right_door_piece)


def cabinet_door(name):
    return s3d.extrude(name, s3d.rect(609.6, 19.05), 1828.8, both=True)


def cabinet_case(name, width=1219.2, depth=628.65, height=1828.8):
    wall = 19.05
    outside = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    cavity = s3d.at(
        s3d.extrude("cavity", s3d.rect(width - 2 * wall, depth - wall), height - 2 * wall, both=True),
        y=-wall / 2,
    )
    return s3d.cut(outside, cavity)
