import sand3d as s3d
import math
ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 20
WALL_THICKNESS = 3
DOVETAIL_BOTTOM_WIDTH = 12
DOVETAIL_TOP_WIDTH = 18
DOVETAIL_HEIGHT = ARM_THICKNESS - 2 * WALL_THICKNESS
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4
MOUNT_CSK_DIAMETER = 8
MOUNT_CSK_ANGLE = 82
RIB_WIDTH = 10
RIB_HEIGHT = ARM_LENGTH - 20
RIB_THICKNESS = 2
POCKET_WIDTH = 15
POCKET_LENGTH = 30
POCKET_DEPTH = 4
base = s3d.at(s3d.box("Base", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH), y=1)
s3d.fillet(base, FILLET_RADIUS, edges="side")
bottom_y = -ARM_THICKNESS / 2 + WALL_THICKNESS + 1
top_y = bottom_y + DOVETAIL_HEIGHT
cavity = s3d.at(s3d.extrude("Dovetail cavity", s3d.poly([(-DOVETAIL_BOTTOM_WIDTH / 2, bottom_y), (DOVETAIL_BOTTOM_WIDTH / 2, bottom_y), (DOVETAIL_TOP_WIDTH / 2, top_y), (-DOVETAIL_TOP_WIDTH / 2, top_y)]), ARM_LENGTH), z=ARM_LENGTH / 2)
s3d.cut(base, cavity)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=10)
hole_frame = s3d.Frame((0, ARM_THICKNESS / 2 + 1, ARM_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
mounts = s3d.grid(2, 2, ARM_WIDTH / 2, ARM_LENGTH / 2, on=hole_frame)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts, csk=(MOUNT_CSK_DIAMETER, MOUNT_CSK_ANGLE))
rib = s3d.at(s3d.box("Rear rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=-ARM_THICKNESS / 2 - RIB_THICKNESS / 2 + 1, z=(ARM_LENGTH - RIB_HEIGHT) / 2)
s3d.join(base, rib)
pocket = s3d.at(s3d.box("Top pocket", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), y=1, z=ARM_LENGTH - POCKET_DEPTH)
s3d.cut(base, pocket)