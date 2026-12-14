import sand3d as s3d

BRACE_LENGTH = 80.0
TOTAL_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 5.0
WEB_THICKNESS = 4.0
SPLIT_WIDTH = 2.0
SPLIT_DEPTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLES_PER_FLANGE = 2
CHAMFER_SIZE = 0.5

bottom = s3d.at(s3d.box("brace", FLANGE_WIDTH, FLANGE_THICKNESS, BRACE_LENGTH), y=-TOTAL_HEIGHT / 2 + FLANGE_THICKNESS / 2)
web = s3d.at(s3d.box("web", WEB_THICKNESS, TOTAL_HEIGHT - 2 * FLANGE_THICKNESS, BRACE_LENGTH), y=0)
top = s3d.at(s3d.box("top flange", FLANGE_WIDTH, FLANGE_THICKNESS, BRACE_LENGTH), y=TOTAL_HEIGHT / 2 - FLANGE_THICKNESS / 2)
s3d.join(bottom, web, top)
start_x = -(FLANGE_WIDTH / 2 - FLANGE_THICKNESS / 2 - HOLE_SPACING / 2)
for i in range(NUM_HOLES_PER_FLANGE):
    x = start_x + i * HOLE_SPACING
    s3d.hole(bottom, HOLE_DIAMETER, on=[s3d.Frame((x, TOTAL_HEIGHT / 2 - FLANGE_THICKNESS / 2, 0)), s3d.Frame((x, -TOTAL_HEIGHT / 2 + FLANGE_THICKNESS / 2, 0))])
split = s3d.at(s3d.box("split cutter", SPLIT_WIDTH, SPLIT_DEPTH, BRACE_LENGTH), y=0)
s3d.cut(bottom, split)
s3d.chamfer(bottom, CHAMFER_SIZE, edges="side")