import sand3d as s3d
import math


def sliding_wedge_assembly():
    fixed_wedge = fixed_wedge_body()
    moving_wedge = wedge(fixed_wedge, "moving_wedge", x=-0.08, y=-45.64, z=34.88, rx=90, rz=11.03)
    return s3d.assembly("sliding_wedge_assembly", fixed_wedge, moving_wedge)


def wedge(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_wedge = s3d.at(moving_wedge_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_wedge, frame, kind="prismatic", range=(0, 0.9))
    return moving_wedge


def fixed_wedge_body():
    wedge_block_1 = s3d.transform(wedge_block("wedge_block_1"), x=-64.11, y=-12.92, z=34.88)
    return s3d.group("fixed_wedge", wedge_block_1)


def moving_wedge_body(name):
    piece = s3d.transform(wedge_block(f"{name}_piece"), x=74.22, y=0, z=-45.24, rx=-90, ry=-11.03, rz=0)
    return s3d.group(name, piece)


def wedge_block(name, width=128.4, depth=117.21, height=69.85):
    outline = s3d.poly([(-width / 2, -depth / 2), (width * 0.32, depth / 2), (width / 2, -depth * 0.28)])
    prism = s3d.extrude(name, outline, height)
    return s3d.at(prism, z=-height / 2)
