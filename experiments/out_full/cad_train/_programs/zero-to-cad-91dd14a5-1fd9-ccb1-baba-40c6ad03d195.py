import sand3d as s3d

PIPE_DIAMETER = 20.0
MAIN_LENGTH = 80.0
BRANCH_LENGTH = 50.0
COLLAR_THICKNESS = 4.0
COLLAR_LENGTH = 30.0
CHAMFER_SIZE = 1.0
CLEARANCE_HOLE_DIA = 8.0

main = s3d.cylinder("main pipe", PIPE_DIAMETER, 2 * MAIN_LENGTH)
branch = s3d.at(s3d.cylinder("branch pipe", PIPE_DIAMETER, 2 * BRANCH_LENGTH), on=s3d.Frame((-BRANCH_LENGTH, 0, MAIN_LENGTH), normal=(1, 0, 0)))
s3d.join(main, branch)
collar = s3d.at(s3d.cylinder("collar", PIPE_DIAMETER + 2 * COLLAR_THICKNESS, 2 * COLLAR_LENGTH), z=MAIN_LENGTH - COLLAR_LENGTH)
s3d.join(main, collar)
s3d.hole(main, CLEARANCE_HOLE_DIA, on=s3d.Frame((0, PIPE_DIAMETER / 2 + COLLAR_THICKNESS, MAIN_LENGTH), normal=(0, -1, 0)), depth=PIPE_DIAMETER + 2 * COLLAR_THICKNESS + CLEARANCE_HOLE_DIA)
s3d.chamfer(main, CHAMFER_SIZE, edges="all")