import math
import sand3d as s3d


def sliding_cube_assembly():
    fixed_blocks = fixed_blocks_body()
    sliding_block = block(fixed_blocks, "sliding_block", z=80)
    return s3d.assembly("sliding_cube_assembly", fixed_blocks, sliding_block)


def block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_block = s3d.at(sliding_block_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_block, frame, kind="prismatic", range=(-21.3, 18.7))
    return sliding_block


def fixed_blocks_body():
    bored_cube_1 = s3d.transform(bored_cube("bored_cube_1"), x=20, y=20, z=60)
    bored_cube_2 = s3d.transform(bored_cube("bored_cube_2"), x=20, y=-20, z=20)
    return s3d.group("fixed_blocks", bored_cube_1, bored_cube_2)


def sliding_block_body(name):
    piece = s3d.transform(bored_cube(f"{name}_piece"), x=-20, y=20, z=-38.7)
    return s3d.group(name, piece)


def bored_cube(name, size=40, bore_d=10):
    block = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    return cross_bores(block, bore_d)


def cross_bores(block, diameter):
    s3d.hole(block, diameter, on=s3d.bbox(block, "+X"))
    s3d.hole(block, diameter, on=s3d.bbox(block, "+Y"))
    s3d.hole(block, diameter, on=s3d.bbox(block, "+Z"))
    return block
