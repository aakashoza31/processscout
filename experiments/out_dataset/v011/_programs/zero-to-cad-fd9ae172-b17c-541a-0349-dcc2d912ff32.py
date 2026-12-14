import sand3d as s3d
import math
OUTER_DIAMETER = 20.0
INNER_DIAMETER = 1.5
COLLAR_LENGTH = 8.0
FLANGE_EXTRA_DIAMETER = 25.0
FLANGE_THICKNESS = 2.0
SET_SCREW_DIAMETER = 6.0
SET_SCREW_OFFSET = 2.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 5.0
TAB_HEIGHT = 3.0
collar = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_LENGTH)
s3d.hole(collar, INNER_DIAMETER)
flange = s3d.at(s3d.cylinder("flange", FLANGE_EXTRA_DIAMETER, FLANGE_THICKNESS), z=COLLAR_LENGTH)
s3d.join(collar, flange)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, COLLAR_LENGTH), x=OUTER_DIAMETER / 2 - TAB_WIDTH / 2, z=COLLAR_LENGTH / 2)
s3d.join(collar, tab)
s3d.hole(collar, SET_SCREW_DIAMETER, on=[(SET_SCREW_OFFSET, 0), (-SET_SCREW_OFFSET, 0)])
s3d.chamfer(collar, CHAMFER_SIZE, edges="top", angle=30)