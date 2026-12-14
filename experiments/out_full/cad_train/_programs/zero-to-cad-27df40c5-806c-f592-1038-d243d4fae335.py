import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 15.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 25.0
MOUNT_PATTERN = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0

ring = s3d.extrude("ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
s3d.chamfer(ring, CHAMFER_SIZE, edges="all", angle=30)
notch = s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH + CHAMFER_SIZE)
notches = s3d.at(notch, on=s3d.ring(MOUNT_PATTERN, OUTER_DIAMETER / 2 - NOTCH_DEPTH / 2), z=THICKNESS - NOTCH_DEPTH / 2)
s3d.cut(ring, notches)
s3d.hole(ring, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_PATTERN, MOUNT_OFFSET))
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS)
rib = s3d.at(rib, x=INNER_DIAMETER / 2 - RIB_THICKNESS / 2)
s3d.join(ring, rib)