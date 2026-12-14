import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
THICKNESS = 10.0
HOLE_DIAMETER = 30.0
HOLE_DEPTH = 8.0
CHAMFER_SIZE = 2.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
RIB_WIDTH = 6.0
RIB_LENGTH = 20.0
RIB_SPACING = 20.0
SET_SCREW_HOLE_DIA = 4.0
SET_SCREW_OFFSET = 15.0
plate = s3d.cylinder("Result", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges=["top", "bottom"], angle=30)
s3d.cut(plate, s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * THICKNESS), z=-THICKNESS / 2))
s3d.hole(plate, SET_SCREW_HOLE_DIA, on=s3d.ring(4, HOLE_DIAMETER / 2 + SET_SCREW_OFFSET))
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), THICKNESS / 4), z=THICKNESS - THICKNESS / 8)
ribs = s3d.at(rib, on=s3d.ring(int((OUTER_DIAMETER - HOLE_DIAMETER) / RIB_SPACING), 0))
s3d.join(plate, ribs)