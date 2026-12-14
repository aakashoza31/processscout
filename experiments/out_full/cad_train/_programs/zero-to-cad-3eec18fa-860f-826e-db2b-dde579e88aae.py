import sand3d as s3d
MAIN_PIPE_DIAMETER = 30
MAIN_PIPE_LENGTH = 80
BRANCH_PIPE_DIAMETER = 20
BRANCH_PIPE_LENGTH = 40
WALL_THICKNESS = 5
SPLIT_LENGTH = 48
SPLIT_DEPTH = 8
CHAMFER_SIZE = 1.5
FLANGE_RADIUS = 45
FLANGE_THICKNESS = 8
MOUNTING_HOLE_DIAMETER = 8
MOUNTING_HOLE_COUNT = 6
MOUNTING_HOLE_RADIUS = 30
BOOLEAN_EPSILON = 0.01
main = s3d.at(s3d.extrude("main", s3d.circle(MAIN_PIPE_DIAMETER), MAIN_PIPE_LENGTH, both=True), z=45, ry=90)
branch = s3d.at(s3d.cylinder("branch", BRANCH_PIPE_DIAMETER, BRANCH_PIPE_LENGTH), x=-36, y=15, z=45)
s3d.join(main, branch)
main_bore = s3d.at(s3d.extrude("main bore", s3d.circle(MAIN_PIPE_DIAMETER-2*WALL_THICKNESS), MAIN_PIPE_LENGTH+2*BOOLEAN_EPSILON, both=True), z=45, ry=90)
s3d.cut(main, main_bore)
branch_bore = s3d.at(s3d.cylinder("branch bore", BRANCH_PIPE_DIAMETER-2*WALL_THICKNESS, BRANCH_PIPE_LENGTH+2*BOOLEAN_EPSILON), x=-36, y=15, z=44.99)
s3d.cut(main, branch_bore)
split = s3d.at(s3d.extrude("split cutter", s3d.rect(SPLIT_DEPTH, MAIN_PIPE_DIAMETER, chamfer=CHAMFER_SIZE), SPLIT_LENGTH), x=-76, y=11, z=45, ry=90)
s3d.cut(main, split)
flange = s3d.at(s3d.extrude("flange", s3d.circle(2*FLANGE_RADIUS), FLANGE_THICKNESS, both=True), x=-44, z=45, ry=90)
s3d.hole(flange, MOUNTING_HOLE_DIAMETER, depth=FLANGE_THICKNESS+2*BOOLEAN_EPSILON, on=s3d.grid(MOUNTING_HOLE_COUNT, 1, MOUNTING_HOLE_RADIUS).turn(ry=90))
s3d.join(main, flange)