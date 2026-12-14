import sand3d as s3d
import math


def rotating_fixture():
    fixed_block = fixed_block_body()
    rotating_block = block(fixed_block, "rotating_block", z=21.34, rx=-90)
    return s3d.assembly("rotating_fixture", fixed_block, rotating_block)


def block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_block = s3d.at(rotating_block_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_block, frame, kind="continuous")
    return rotating_block


def fixed_block_body():
    perforated_block_2 = s3d.transform(perforated_block("perforated_block_2"), x=0, y=6, z=12.5, rx=0, ry=0, rz=0)
    return s3d.group("fixed_block", perforated_block_2)


def rotating_block_body(name):
    rotating_block_piece = s3d.transform(perforated_block(f"{name}_piece"), x=0, y=8.84, z=-6, rx=90, ry=0, rz=0)
    return s3d.group(name, rotating_block_piece)


def perforated_block(name, w=17, d=12, h=25, bore_d=2.4, counter_d=4.4, counter_depth=2):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    counterbore(block, -4, 6.08, d, bore_d, counter_d, counter_depth)
    counterbore(block, 0, 8.84, d, bore_d, counter_d, counter_depth)
    counterbore(block, 0, 0.87, d, bore_d, counter_d, counter_depth)
    counterbore(block, 4.31, -4.04, d, bore_d, counter_d, counter_depth)
    counterbore(block, -4.02, -6.79, d, bore_d, counter_d, counter_depth)
    return block


def counterbore(block, x, z, depth, bore_d, counter_d, counter_depth):
    return s3d.hole(
        block,
        bore_d,
        depth=depth,
        cbore=(counter_d, counter_depth),
        on=s3d.local(block, x=x, y=-depth / 2, z=z, rx=90),
    )
