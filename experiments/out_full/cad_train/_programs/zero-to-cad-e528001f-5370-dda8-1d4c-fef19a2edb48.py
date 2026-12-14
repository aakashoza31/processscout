import sand3d as s3d
import math

ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 8
RIB_HEIGHT = 4
RIB_WIDTH = 10
RIB_MARGIN = 2
HOLE_CENTER_X = 40
SHAFT_DIAMETER = 5
COUNTERSINK_DIAMETER = 9
COUNTERSINK_ANGLE = 90
CHAMFER_SIZE = 0.8
TAB_LENGTH = 12
TAB_WIDTH = 6
TAB_THICKNESS = 3
TAB_HOLE_DIA = 4

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_WIDTH - 2 * RIB_MARGIN, RIB_HEIGHT), z=ARM_THICKNESS)
tab_x = ARM_LENGTH / 2 - TAB_LENGTH / 2
tabs = s3d.at(s3d.box("tabs", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), on=s3d.grid(2, 1, 2 * tab_x), z=ARM_THICKNESS)
s3d.join(arm, rib, tabs)
hole_x = -ARM_LENGTH / 2 + HOLE_CENTER_X
s3d.hole(arm, SHAFT_DIAMETER, on=(hole_x, 0))
s3d.hole(arm, TAB_HOLE_DIA, on=s3d.grid(2, 1, 2 * tab_x))
s3d.hole(arm, SHAFT_DIAMETER, on=(hole_x, 0), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(arm, CHAMFER_SIZE, edges="side")