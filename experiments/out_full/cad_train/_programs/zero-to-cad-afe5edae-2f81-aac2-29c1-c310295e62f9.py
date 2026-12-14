import sand3d as s3d

MAIN_PIPE_DIAMETER = 40.0
PIPE_WALL_THICKNESS = 5.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_LENGTH = 30.0
CHAMFER_DISTANCE = 1.0
RELIEF_HOLE_DIAMETER = 4.0
RELIEF_HOLE_SPACING_ANGLE = 45.0
RELIEF_HOLE_START_ANGLE = 0.0
RELIEF_HOLE_ALONG_BRANCH = 15.0

main_radius = MAIN_PIPE_DIAMETER / 2
branch_start_x = main_radius - PIPE_WALL_THICKNESS / 2 - 13.75
branch_x = branch_start_x + RELIEF_HOLE_ALONG_BRANCH
branch_z = 20
tee = s3d.at(s3d.cylinder("tee", MAIN_PIPE_DIAMETER, MAIN_PIPE_LENGTH), x=-13.75, z=20)
branch = s3d.at(s3d.cylinder("branch", MAIN_PIPE_DIAMETER, BRANCH_LENGTH), x=branch_start_x, z=20, ry=90)
tee = s3d.join(tee, branch)
tee = s3d.chamfer(tee, CHAMFER_DISTANCE, edges="branch.top")
hole_frames = s3d.ring(8, main_radius - PIPE_WALL_THICKNESS / 2, start=RELIEF_HOLE_START_ANGLE, on=s3d.Frame((branch_x, 0, branch_z), normal=(1, 0, 0)))
s3d.hole(tee, RELIEF_HOLE_DIAMETER, depth=PIPE_WALL_THICKNESS * 2, on=hole_frames)