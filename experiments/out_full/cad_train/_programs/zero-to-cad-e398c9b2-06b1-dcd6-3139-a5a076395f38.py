import sand3d as s3d

OUTER_RADIUS = 35.0
HUB_RADIUS = 15.0
HUB_HEIGHT = 8.0
FILLET_RADIUS = 2.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
POCKET_OFFSET = HUB_RADIUS / 2.0
SET_SCREW_DIAMETER = 2.0
SET_SCREW_HEAD_DIAMETER = 4.0
SET_SCREW_HEAD_HEIGHT = 2.0
TOOTH_WIDTH = 6.0
TOOTH_DEPTH = 3.0
TOOTH_COUNT = 6
CUT_EXTRA_DEPTH = HUB_HEIGHT
CUTTER_OVERLAP = 0.1
RIM_CHAMFER = 0.5

pulley = s3d.tube("Pulley", OUTER_RADIUS * 2, HUB_RADIUS * 2, HUB_HEIGHT)
s3d.fillet(pulley, FILLET_RADIUS, edges="all")
tooth_tool = s3d.extrude("Tooth cutter", s3d.rect(TOOTH_WIDTH, TOOTH_DEPTH), HUB_HEIGHT + CUTTER_OVERLAP)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(TOOTH_COUNT, OUTER_RADIUS - TOOTH_DEPTH / 2))
s3d.cut(pulley, tooth_tools)
s3d.chamfer(pulley, RIM_CHAMFER, edges="top bottom")