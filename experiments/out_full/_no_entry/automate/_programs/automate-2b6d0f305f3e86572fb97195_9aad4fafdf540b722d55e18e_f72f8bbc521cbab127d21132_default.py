import sand3d as s3d


def adjustable_mounting_bracket():
    mounting_plate = mounting_plate_body()
    part_b_body = bracket(mounting_plate, "part_b_body", x=54.96, y=-27.97, z=30.01, rx=0, ry=0, rz=0)
    return s3d.assembly("adjustable_mounting_bracket", mounting_plate, part_b_body, part_b_body=part_b_body)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_shape(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-6.3, 6.3))
    return part_b_body


def mounting_plate_body():
    backing_plate_piece = s3d.transform(backing_plate("backing_plate"), x=-0.04, y=-27.47, z=30.01, rx=0, ry=0, rz=0)
    return s3d.group("mounting_plate", backing_plate_piece)


def part_b_body_shape(name):
    part_b_piece = s3d.transform(part_b(name), x=-55, y=28, z=1.5, rx=0, ry=0, rz=0)
    return s3d.group(name, part_b_piece)


def backing_plate(name):
    return s3d.extrude(name, s3d.rect(110.0, 1.0), 60.0, both=True)


def part_b(name, w=110, d=60, h=63):
    t = h / 21
    flange = s3d.at(s3d.extrude("flange", s3d.rect(w, d), t), z=h / 2 - t)
    web = s3d.at(s3d.extrude("web", s3d.rect(2 * t / 3, d - 2), h - t), x=w / 2 - t / 3, y=-1, z=-h / 2)
    return s3d.join(flange, web)
