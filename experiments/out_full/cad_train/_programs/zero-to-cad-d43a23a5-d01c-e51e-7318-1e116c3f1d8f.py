import sand3d as s3d

BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 8.0
RIB_THICKNESS = 4.0
CENTRAL_RIB_WIDTH = 6.0
CENTRAL_RIB_TOTAL_LENGTH = 30.0
SPLIT_RATIO = 0.5
BRANCH_ANGLE = 30.0
COUNTERSINK_DIAMETER = 5.0
CHAMFER_DISTANCE = 2.0

split_length = CENTRAL_RIB_TOTAL_LENGTH * SPLIT_RATIO
branch_length = (CENTRAL_RIB_TOTAL_LENGTH - split_length) / 2.0
base = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)

rib = s3d.extrude("Rib", s3d.rect(CENTRAL_RIB_WIDTH, split_length), RIB_THICKNESS)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
rib = s3d.at(rib, y=-split_length / 2, z=BRACKET_THICKNESS)

branch = s3d.extrude("Branch", s3d.rect(CENTRAL_RIB_WIDTH, branch_length), RIB_THICKNESS)
s3d.chamfer(branch, CHAMFER_DISTANCE, edges="top")
branch = s3d.at(branch, y=-(split_length + branch_length / 2), z=BRACKET_THICKNESS, rz=BRANCH_ANGLE)
branch_other = s3d.copy(branch)
branch_other = s3d.at(branch_other, rz=-BRANCH_ANGLE)

s3d.join(base, rib, branch, branch_other)
s3d.hole(base, COUNTERSINK_DIAMETER)
