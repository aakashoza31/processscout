import sand3d as s3d
import math


def block_assembly():
    part_a = part_a_body()
    part_b_body = rotating_mount(part_a, "part_b_body", x=-0.01, y=0.01, z=19.69, rx=-90)
    return s3d.assembly("block_assembly", part_a, part_b_body)


def rotating_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def part_a_body():
    rectangular_block_piece = block("rectangular_block_piece", 38.53, 25.4, 39.45)
    rectangular_block_piece = s3d.transform(rectangular_block_piece, x=-0.01, y=12.71, z=19.69, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", rectangular_block_piece)


def part_b_body_body(name):
    rotating_block_piece = block(f"{name}_piece", 39.02, 25.4, 28.94)
    rotating_block_piece = s3d.transform(rotating_block_piece, x=0, y=0, z=-12.7, rx=90, ry=0, rz=0)
    return s3d.group(name, rotating_block_piece)


def block(name, sx=38.53, sy=25.4, sz=39.45):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
