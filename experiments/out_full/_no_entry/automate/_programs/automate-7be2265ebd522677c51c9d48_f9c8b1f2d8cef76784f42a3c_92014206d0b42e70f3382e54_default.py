import sand3d as s3d


def hinged_door():
    fixed_structure = fixed_structure_body()
    swinging_door = door_leaf(fixed_structure, "swinging_door", x=-642.78, y=-97.66, z=950)
    return s3d.assembly("hinged_door", fixed_structure, swinging_door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_door = s3d.at(swinging_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_door, frame, kind="continuous")
    return swinging_door


def fixed_structure_body():
    part_a_piece = s3d.transform(part_a("part_a"), x=-0.04, y=0.02, z=1000, rz=7.54)
    return s3d.group("fixed_structure", part_a_piece)


def swinging_door_body(name):
    piece = s3d.transform(door_panel(f"{name}_piece"), x=637.5, y=12.5, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def part_a(name, width=1500, depth=25, height=2000, rail=100):
    top = s3d.at(s3d.extrude(name, s3d.rect(width, depth), rail, both=True), z=(height - rail) / 2)
    leg = s3d.extrude("leg", s3d.rect(rail, depth), height - rail, both=True)
    left = s3d.at(s3d.copy(leg), x=-(width - rail) / 2, z=-(rail / 2))
    right = s3d.at(leg, x=(width - rail) / 2, z=-(rail / 2))
    s3d.join(top, left, right)
    return top


def door_panel(name):
    return s3d.extrude(name, s3d.rect(1275.0, 25.0), 1900.0, both=True)
