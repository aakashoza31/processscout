import sand3d as s3d


def lead_screw_guide():
    part_b = part_b_body()
    part_a = sliding_spinning_body(part_b, "part_a_body", x=-15.01, y=-100.05, z=15, rx=-90, ry=-16.53)
    return s3d.assembly("lead_screw_guide", part_b, part_a, part_b=part_b, part_a_body=part_a)


def sliding_spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(part_a_body_function(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_a_body, frame, kind="prismatic", range=(-20, 20))
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def part_b_body():
    piece = guide_block("guide_block_piece")
    piece = s3d.transform(piece, x=-0.01, y=5.3, z=15)
    return s3d.group("part_b_body", piece)


def part_a_body_function(name):
    piece = lead_screw(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=100)
    return s3d.group(name, piece)


def lead_screw(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 200.0, both=True))


def guide_block(name, w=40, d=50, h=30, wall=10, ear_d=10, bore_d=5):
    block = s3d.at(s3d.extrude(name, s3d.rect(w - wall, d), h, both=True), x=wall / 2)
    block = guide_slot(block, wall, d - wall, h, wall / 2, -wall / 2)
    ear = guide_ear("ear", ear_d, d, -w / 2 + ear_d / 2)
    block = s3d.join(block, ear)
    block = guide_bore(block, bore_d, -w / 2 + ear_d / 2)
    return block


def guide_slot(block, width, length, height, x, y):
    tool = s3d.at(s3d.extrude("slot", s3d.rect(width, length), height, both=True), x=x, y=y)
    return s3d.cut(block, tool)


def guide_ear(name, diameter, length, x):
    ear = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), x=x, rx=90)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(diameter / 2, length), diameter, both=True), x=x + diameter / 4)
    return s3d.join(ear, neck)


def guide_bore(block, diameter, x):
    return s3d.hole(block, diameter, on=s3d.Frame((x, 0, 0), normal=(0, 1, 0)))
