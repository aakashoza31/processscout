import sand3d as s3d


def linear_slide_assembly():
    part_b = part_b_body()
    sliding_carriage = carriage(part_b, "sliding_carriage", x=-74.79, y=-35.25, z=84.2, ry=90)
    return s3d.assembly("linear_slide_assembly", part_b, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(sliding_carriage_body(f"{name}_slide"), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(0, 197.8))
    return slide


def part_b_body():
    slide_block_1 = s3d.transform(block("slide_block_1", 95.98, 25.4, 48.19), x=-2.99, y=1, z=86.22, rx=90, ry=0, rz=90)
    guide_plate_1 = s3d.transform(
        block("guide_plate_1", 105.51, 25.4, 84.23), x=70.25, y=-22.32, z=48.91, rx=0, ry=0, rz=0
    )
    guide_plate_2 = s3d.transform(
        block("guide_plate_2", 105.51, 25.4, 84.23), x=-22.03, y=-47.95, z=42.08, rx=0, ry=0, rz=0
    )
    return s3d.group("part_b_body", slide_block_1, guide_plate_1, guide_plate_2)


def sliding_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 95.98, 25.4, 48.19), x=-12.7, y=47.99, z=-24.09, rx=0, ry=0, rz=90)
    return s3d.group(name, piece)


def block(name, sx=95.98, sy=25.4, sz=48.19):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
