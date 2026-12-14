import sand3d as s3d
BASE_DIAMETER = 60.0
SPACER_HEIGHT = 10.0
FLANGE_HEIGHT = 5.0
FLANGE_OUTER_DIAMETER = 80.0
HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 4.0
RELIEF_WIDTH = 8.0
RELIEF_DEPTH = 3.0
RELIEF_COUNT = 6
CHAMFER_SIZE = 0.8
base = s3d.cylinder("spacer", BASE_DIAMETER, SPACER_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_HEIGHT), z=SPACER_HEIGHT)
s3d.join(base, flange)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
cut_h = RELIEF_DEPTH + CHAMFER_SIZE
cut_z = SPACER_HEIGHT + FLANGE_HEIGHT - RELIEF_DEPTH
center_tool = s3d.at(s3d.box("center relief", RELIEF_WIDTH, RELIEF_DEPTH, cut_h), z=cut_z)
s3d.cut(base, center_tool)
perimeter_tool = s3d.at(s3d.box("perimeter relief", RELIEF_WIDTH, RELIEF_DEPTH, cut_h), z=cut_z, on=s3d.ring(RELIEF_COUNT, FLANGE_OUTER_DIAMETER/2 - RELIEF_WIDTH/2))
s3d.cut(base, perimeter_tool)
s3d.hole(base, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=(0,0))