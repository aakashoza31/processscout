import sand3d as s3d
import math

CROSS_ARM_LENGTH = 80.0
CROSS_ARM_WIDTH = 20.0
THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
THROUGH_HOLE_DIAMETER = 15.0
COUNTERSINK_DIAMETER = 25.0
COUNTERSINK_ANGLE = 90.0
MOUNT_HOLE_OFFSET = 30.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 3.0
RIB_SPACING = 15.0

part = s3d.extrude("cross", s3d.rect(CROSS_ARM_WIDTH, CROSS_ARM_LENGTH), THICKNESS)
arm = s3d.extrude("horizontal arm", s3d.rect(CROSS_ARM_LENGTH, CROSS_ARM_WIDTH), THICKNESS)
s3d.join(part, arm)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(part, boss)
s3d.hole(part, THROUGH_HOLE_DIAMETER, depth=THICKNESS + BOSS_HEIGHT)
s3d.hole(part, THROUGH_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0))
countersink_depth = (COUNTERSINK_DIAMETER - THROUGH_HOLE_DIAMETER) / 2
sink = s3d.cone("underside countersink", COUNTERSINK_DIAMETER, countersink_depth, d2=THROUGH_HOLE_DIAMETER)
s3d.cut(part, s3d.at(sink, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0)))
rib_cutter_depth = RIB_DEPTH + CHAMFER_SIZE
rib_cutter = s3d.box("underside rib recess", RIB_WIDTH, RIB_HEIGHT, rib_cutter_depth)
rib_frames = [s3d.Frame((0, 0, 0)), s3d.Frame((0, RIB_SPACING, 0))]
s3d.cut(part, s3d.at(rib_cutter, on=rib_frames, z=-CHAMFER_SIZE))
s3d.chamfer(part, CHAMFER_SIZE, edges="side")