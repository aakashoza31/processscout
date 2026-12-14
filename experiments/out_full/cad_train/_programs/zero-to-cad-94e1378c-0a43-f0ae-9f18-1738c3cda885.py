import sand3d as s3d

MAIN_LENGTH = 80.0
MAIN_DIAMETER = 30.0
SPLIT_GAP = 6.0
SIDE_BRANCH_LENGTH = 40.0
SIDE_BRANCH_WIDTH = 30.0
EXTRUDE_DEPTH = 20.0
WALL_THICKNESS = 3.0
THROUGH_HOLE_DIA = 8.0
ENTRY_CHAMFER = 1.0

main_half_length = (MAIN_LENGTH - SPLIT_GAP) / 2
branch_y = MAIN_DIAMETER / 2 + SIDE_BRANCH_WIDTH / 2
left = s3d.at(s3d.box("left main", main_half_length, MAIN_DIAMETER, EXTRUDE_DEPTH), x=-(main_half_length / 2 + SPLIT_GAP / 2))
right = s3d.at(s3d.box("right main", main_half_length, MAIN_DIAMETER, EXTRUDE_DEPTH), x=main_half_length / 2 + SPLIT_GAP / 2)
branch = s3d.at(s3d.box("side branch", SIDE_BRANCH_LENGTH, SIDE_BRANCH_WIDTH, EXTRUDE_DEPTH), y=branch_y)
body = s3d.join(left, right, branch)
s3d.chamfer(body, ENTRY_CHAMFER, angle=89)
s3d.hole(body, THROUGH_HOLE_DIA, on=(0, branch_y))