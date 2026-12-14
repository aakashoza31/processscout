import sand3d as s3d
import math
OUTER_RADIUS = 45.0
PLATE_THICKNESS = 8.0
CENTRAL_CYL_RADIUS = 12.0
BOSS_HEIGHT = 6.0
SLOT_INNER_RADIUS = 20.0
SLOT_OUTER_RADIUS = 30.0
SLOT_DEPTH = PLATE_THICKNESS * 0.5
CHAMFER_DIST = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = OUTER_RADIUS - 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING_DEG = 30.0
plate = s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
boss = s3d.cylinder("boss", CENTRAL_CYL_RADIUS * 2, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DIST, edges="top", angle=30.0)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
groove = s3d.tube("groove cutter", SLOT_OUTER_RADIUS * 2, SLOT_INNER_RADIUS * 2, SLOT_DEPTH)
groove = s3d.at(groove, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0))