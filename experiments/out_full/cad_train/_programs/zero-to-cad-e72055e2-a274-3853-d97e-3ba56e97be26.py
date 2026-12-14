import sand3d as s3d
import math

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 8.0
BOSS_RADIUS = 6.0
BOSS_DEPTH = 4.0
PIVOT_HOLE_DIAMETER = 3.0
PIVOT_HOLE_DEPTH = LEAF_THICKNESS - 1.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0

plate = s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
rib_count = int((LEAF_LENGTH - 20) // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, LEAF_WIDTH - 6, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), x=-6)
s3d.join(plate, ribs)
boss_x = LEAF_LENGTH / 2 - 10
s3d.hole(plate, BOSS_RADIUS * 2, depth=BOSS_DEPTH, on=(boss_x, 0))
s3d.hole(plate, PIVOT_HOLE_DIAMETER, depth=PIVOT_HOLE_DEPTH, on=(boss_x, 0))
mount_offset_y = LEAF_WIDTH / 2 - 8
mounts = s3d.grid(2, 2, MOUNT_HOLE_SPACING, mount_offset_y)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)