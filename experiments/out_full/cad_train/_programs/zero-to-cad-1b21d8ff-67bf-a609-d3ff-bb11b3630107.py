import sand3d as s3d
import math
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 4.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 6.0
HOLE_ROWS = 2
HOLES_PER_ROW = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_Y_OFFSET = 5.0

chamfer_distance = ARM_THICKNESS * math.tan(math.radians(30))
arm = s3d.extrude("Arm", s3d.poly([(-ARM_LENGTH / 2, -ARM_WIDTH / 2 + chamfer_distance), (-ARM_LENGTH / 2 + chamfer_distance, -ARM_WIDTH / 2), (ARM_LENGTH / 2 - chamfer_distance, -ARM_WIDTH / 2), (ARM_LENGTH / 2, -ARM_WIDTH / 2 + chamfer_distance), (ARM_LENGTH / 2, ARM_WIDTH / 2 - chamfer_distance), (ARM_LENGTH / 2 - chamfer_distance, ARM_WIDTH / 2), (-ARM_LENGTH / 2 + chamfer_distance, ARM_WIDTH / 2), (-ARM_LENGTH / 2, ARM_WIDTH / 2 - chamfer_distance)]), ARM_THICKNESS)
groove = s3d.at(s3d.box("Groove", GROOVE_WIDTH, ARM_WIDTH + ARM_THICKNESS + RIB_HEIGHT, GROOVE_DEPTH), z=ARM_THICKNESS - GROOVE_DEPTH)
s3d.cut(arm, groove)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, ARM_WIDTH - 2 * RIB_Y_OFFSET, RIB_HEIGHT), on=s3d.grid(2, 1, ARM_LENGTH / 2), y=RIB_Y_OFFSET, z=ARM_THICKNESS)
s3d.join(arm, ribs)
s3d.hole(arm, HOLE_DIAMETER, depth=2, on=[(-HOLE_SPACING_X, -HOLE_SPACING_Y / 2), (HOLE_SPACING_X, -HOLE_SPACING_Y / 2)])
s3d.hole(arm, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-HOLE_SPACING_X, HOLE_SPACING_Y / 2), (HOLE_SPACING_X, HOLE_SPACING_Y / 2)])