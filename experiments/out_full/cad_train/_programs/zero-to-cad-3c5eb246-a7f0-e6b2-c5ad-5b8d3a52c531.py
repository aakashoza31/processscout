import sand3d as s3d
import math

HEAD_FLAT_DISTANCE = 12.0
HEAD_THICKNESS = 5.0
SHANK_DIAMETER = 5.0
SHANK_LENGTH = 30.0
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5
LID_TAB_LENGTH = 8.0
LID_TAB_WIDTH = 4.0
LID_TAB_HEIGHT = 6.0
CLEARANCE_HOLE_DIAMETER = 2.5
CLEARANCE_HOLE_DEPTH = 35.0
TAB_OVERLAP = 0.5

head = s3d.extrude("hex head", s3d.polygon(6, HEAD_FLAT_DISTANCE * 2 / math.sqrt(3.0)), HEAD_THICKNESS)
head = s3d.at(head, x=-2.0, rz=60)
s3d.fillet(head, FILLET_RADIUS, edges="all")
shank = s3d.at(s3d.cylinder("shank", SHANK_DIAMETER, SHANK_LENGTH), x=-2.0, z=HEAD_THICKNESS)
s3d.chamfer(shank, CHAMFER_DISTANCE, edges="all")
s3d.join(head, shank)
s3d.hole(head, CLEARANCE_HOLE_DIAMETER, depth=CLEARANCE_HOLE_DEPTH)
tab = s3d.at(s3d.box("lid tab", LID_TAB_LENGTH, LID_TAB_WIDTH, LID_TAB_HEIGHT), x=SHANK_DIAMETER / 2 + LID_TAB_LENGTH / 2 - TAB_OVERLAP - 2.0, z=HEAD_THICKNESS + SHANK_LENGTH / 2 - LID_TAB_HEIGHT / 2)
s3d.join(head, tab)