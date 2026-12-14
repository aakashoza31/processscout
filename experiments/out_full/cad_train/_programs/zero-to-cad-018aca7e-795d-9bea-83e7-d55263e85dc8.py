import sand3d as s3d
import math

LID_SIZE = 80.0
LID_THICKNESS = 5.0
BRACE_WIDTH = 3.0
BRACE_FILLET = 1.0
OUTER_FILLET = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
SIDE_RIB_HEIGHT = 6.0
SIDE_RIB_THICKNESS = 2.0
RIB_FILLET = 0.5

brace_length = math.sqrt(2) * LID_SIZE
lid = s3d.at(s3d.box("Lid", LID_SIZE, LID_SIZE, LID_THICKNESS), z=LID_THICKNESS / 2)
s3d.fillet(lid, OUTER_FILLET, edges="top")
brace = s3d.at(s3d.box("Brace", brace_length, BRACE_WIDTH, 2 * LID_THICKNESS), rz=45)
s3d.fillet(brace, BRACE_FILLET, edges="side")
rib = s3d.at(s3d.box("Side rib", LID_THICKNESS, SIDE_RIB_THICKNESS, SIDE_RIB_HEIGHT), x=LID_SIZE / 2 + LID_THICKNESS / 2, z=(LID_THICKNESS - SIDE_RIB_HEIGHT) / 2)
s3d.fillet(rib, RIB_FILLET, edges="top")
s3d.join(lid, brace, rib)
s3d.hole(lid, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))