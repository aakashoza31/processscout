import sand3d as s3d
import math
BACK_WIDTH = 80.0
THICKNESS = 15.0
DEPTH = 30.0
FRONT_WIDTH = 70.0
FRONT_ANGLE = 10.0
FRONT_HEIGHT_OFFSET = 0.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 15.0
MOUTH_CHAMFER = 1.0
STEM_HOLE_DIAMETER = 8.0
rear = s3d.at(s3d.rect(BACK_WIDTH, THICKNESS), y=0, rx=90)
front = s3d.at(s3d.rect(FRONT_WIDTH, THICKNESS), y=DEPTH, rx=80)
base = s3d.loft("PressureTransducerMount", rear, front)
s3d.chamfer(base, EDGE_CHAMFER, angle=30)
pocket_tool = s3d.at(s3d.box("pocket_tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT + THICKNESS), y=DEPTH - POCKET_DEPTH / 2)
s3d.chamfer(pocket_tool, MOUTH_CHAMFER, edges="all")
s3d.cut(base, pocket_tool)
hole_frame = s3d.Frame((0, DEPTH / 2, 0), normal=(0, 1, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=hole_frame), depth=DEPTH * 2)
s3d.hole(base, STEM_HOLE_DIAMETER, on=hole_frame, depth=DEPTH * 2)
s3d.transform(base, y=-DEPTH / 2, z=THICKNESS / 2)