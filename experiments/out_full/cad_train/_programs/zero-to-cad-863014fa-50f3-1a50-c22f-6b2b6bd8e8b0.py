import sand3d as s3d

MAIN_DIAMETER = 30
MAIN_THICKNESS = 4
MAIN_LENGTH = 80
BRANCH_DIAMETER = 20
BRANCH_THICKNESS = 3
BRANCH_LENGTH = 50
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 1
HOLE_DIAMETER = 5
HOLE_OFFSET = 12

main_pipe = s3d.tube("main pipe", MAIN_DIAMETER, MAIN_DIAMETER - 2 * MAIN_THICKNESS, 2 * MAIN_LENGTH)
s3d.soften(main_pipe, FILLET_RADIUS, angle=30)
branch_pipe = s3d.tube("branch pipe", BRANCH_DIAMETER, BRANCH_DIAMETER - 2 * BRANCH_THICKNESS, 2 * BRANCH_LENGTH)
branch_pipe = s3d.at(branch_pipe, rx=90, y=BRANCH_LENGTH, z=MAIN_LENGTH)
s3d.join(main_pipe, branch_pipe)
hole_frames = [s3d.Frame((-HOLE_OFFSET, -BRANCH_LENGTH, MAIN_LENGTH), normal=(0, 1, 0)), s3d.Frame((HOLE_OFFSET, -BRANCH_LENGTH, MAIN_LENGTH), normal=(0, 1, 0))]
s3d.hole(main_pipe, HOLE_DIAMETER, depth=MAIN_LENGTH + BRANCH_LENGTH, on=hole_frames)