import sand3d as s3d
import math


def pivoting_bearing_mount():
    fixed_bearing = fixed_bearing_body()
    pivoting_bearing = bearing_mount(fixed_bearing, "pivoting_bearing", x=36.14, y=11.2, z=120.12, rx=-90, ry=-11.97)
    return s3d.assembly("pivoting_bearing_mount", fixed_bearing, pivoting_bearing)


def bearing_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing = s3d.at(pivoting_bearing_body(name), on=frame)
    s3d.joint(f"{name}_spin", bearing, frame, kind="continuous")
    return bearing


def fixed_bearing_body():
    bearing_block_1 = s3d.transform(bearing_block("bearing_block_1"), x=47.55, y=-28.8, z=66.31, ry=-11.97)
    bearing_block_3 = s3d.transform(bearing_block("bearing_block_3"), x=-57.69, y=-51.14, z=90.62)
    return s3d.group("fixed_bearing", bearing_block_1, bearing_block_3)


def pivoting_bearing_body(name):
    piece = s3d.transform(bearing_block(f"{name}_piece"), x=0, y=0, z=40, rx=90, rz=11.97)
    return s3d.group(name, piece)


def bearing_block(name, width=121.04, depth=80, height=110.01, corner_r=10, bore_d=50, bore_depth=50, bore_x=5.99):
    block = s3d.extrude(name, s3d.rect(width, height, r=corner_r), depth, both=True, on=s3d.Frame(normal=(0, -1, 0)))
    blind_bore(block, bore_d, bore_depth, bore_x)
    return block


def blind_bore(block, diameter, depth, x):
    return s3d.hole(block, diameter, depth=depth, on=s3d.bbox(block, "+Z").move(x=x))
