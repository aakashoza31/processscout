import sand3d as s3d

MAIN_RADIUS = 12
MAIN_LENGTH = 80
BRANCH_RADIUS = 12
BRANCH_LENGTH = 40
HOLE_DIAMETER = 6
HOLE_SPACING = 15
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_DISTANCE = 2
POCKET_WIDTH = 20
POCKET_DEPTH = 10

main_pipe = s3d.extrude("main pipe", s3d.circle(2 * MAIN_RADIUS), MAIN_LENGTH, both=True)
s3d.transform(main_pipe, ry=90, z=MAIN_RADIUS)
branch_pipe = s3d.extrude("branch pipe", s3d.circle(2 * BRANCH_RADIUS), BRANCH_LENGTH, both=True)
s3d.transform(branch_pipe, rx=90, z=MAIN_RADIUS)
s3d.join(main_pipe, branch_pipe)
s3d.chamfer(main_pipe, CHAMFER_DISTANCE, edges=("main pipe.top", "main pipe.bottom"), angle=45)
pocket_tool = s3d.at(s3d.box("pocket cutter", POCKET_DEPTH + CHAMFER_DISTANCE, POCKET_WIDTH, POCKET_WIDTH), x=MAIN_LENGTH / 2 - POCKET_DEPTH / 2, z=MAIN_RADIUS)
s3d.cut(main_pipe, pocket_tool)
branch_end = s3d.Frame((0, BRANCH_LENGTH / 2, MAIN_RADIUS), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(main_pipe, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING, on=branch_end))