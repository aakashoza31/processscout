import sand3d as s3d

MAIN_DIAMETER = 60.0
MAIN_LENGTH = 80.0
BRANCH_DIAMETER = 40.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_COUNT = 4
FILLET_RADIUS = 1.0
TAP_HOLE_DIAMETER = 8.0
TAP_HOLE_DEPTH = 25.0
BRANCH_LENGTH = 60.0

main_pipe = s3d.tube("Main pipe", MAIN_DIAMETER, MAIN_DIAMETER - 2 * WALL_THICKNESS, MAIN_LENGTH)
branch = s3d.at(s3d.tube("Branch pipe", BRANCH_DIAMETER, BRANCH_DIAMETER - 2 * WALL_THICKNESS, BRANCH_LENGTH), z=-BRANCH_LENGTH / 2)
branch_pipe = s3d.transform(branch, ry=90)
tree = s3d.join(main_pipe, branch_pipe)
s3d.hole(tree, TAP_HOLE_DIAMETER, depth=TAP_HOLE_DEPTH, on=s3d.local(tree, x=BRANCH_LENGTH / 2, ry=90))
ribs = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), MAIN_LENGTH, both=True)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, MAIN_DIAMETER / 2 - WALL_THICKNESS / 2))
s3d.join(tree, ribs)
s3d.soften(tree, FILLET_RADIUS, angle=30)
s3d.at(tree, z=MAIN_LENGTH / 2)