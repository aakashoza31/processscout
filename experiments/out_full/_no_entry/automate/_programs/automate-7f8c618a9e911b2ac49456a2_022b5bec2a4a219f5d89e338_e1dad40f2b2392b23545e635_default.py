import sand3d as s3d


def linear_block_slide():
    fixed_support = fixed_support_body()
    moving_carriage = carriage(fixed_support, "moving_carriage", x=260.71, y=-152.5, z=115.04, ry=90)
    return s3d.assembly("linear_block_slide", fixed_support, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-866.5, 0))
    return moving_carriage


def fixed_support_body():
    rectangular_block_1 = rectangular_block("rectangular_block_1")
    rectangular_block_1 = s3d.transform(rectangular_block_1, x=-433.26, y=152.5, z=115.04, rx=0, ry=0, rz=0)
    rectangular_block_2 = rectangular_block("rectangular_block_2")
    rectangular_block_2 = s3d.transform(rectangular_block_2, x=-433.26, y=-152.5, z=115.04, rx=0, ry=0, rz=0)
    return s3d.group("fixed_support", rectangular_block_1, rectangular_block_2)


def moving_carriage_body(name):
    moving_carriage_piece = rectangular_block(f"{name}_piece")
    moving_carriage_piece = s3d.transform(moving_carriage_piece, x=0, y=0, z=172.5, rx=0, ry=90, rz=0)
    return s3d.group(name, moving_carriage_piece)


def rectangular_block(name):
    return s3d.extrude(name, s3d.rect(345.0, 305.0), 230.0, both=True)
