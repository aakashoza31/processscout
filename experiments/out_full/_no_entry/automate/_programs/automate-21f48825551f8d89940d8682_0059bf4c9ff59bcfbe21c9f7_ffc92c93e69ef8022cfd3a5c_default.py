import sand3d as s3d


def hinged_blocks():
    fixed_block = fixed_block_body()
    moving_block = spinning_block(fixed_block, "moving_block", x=-10.39, y=22.5, z=0.01, ry=90)
    return s3d.assembly("hinged_blocks", fixed_block, moving_block)


def spinning_block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block = s3d.at(moving_block_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", block, frame, kind="continuous")
    return block


def fixed_block_body():
    block_1 = s3d.transform(block("block_1"), x=7.53, y=16.2, z=19.25, rx=-20, ry=0, rz=0)
    return s3d.group("fixed_block", block_1)


def moving_block_body(name):
    piece = s3d.transform(block(f"{name}_piece"), x=-15.93, y=-27.92, z=-12.5, rx=90, ry=0, rz=90)
    return s3d.group(name, piece)


def block(name):
    return s3d.extrude(name, s3d.rect(55.85, 25.0), 31.86, both=True)
