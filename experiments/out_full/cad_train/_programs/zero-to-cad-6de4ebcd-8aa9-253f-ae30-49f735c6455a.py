import sand3d as s3d

PIPE_RADIUS = 8
MAIN_PIPE_LENGTH = 80
BRANCH_PIPE_LENGTH = 50
RIB_COUNT = 4
RIB_THICKNESS = 2
RIB_DEPTH = 3
RIB_AXIAL_LENGTH = 48
CHAMFER_SIZE = 0.8
HOLE_DIA = 4
HOLE_SPACING = 20
OVERLAP = 0.5

main_pipe = s3d.cylinder("main_pipe", PIPE_RADIUS * 2, MAIN_PIPE_LENGTH)
branch_body_length = BRANCH_PIPE_LENGTH - CHAMFER_SIZE
branch_body = s3d.at(s3d.cylinder("branch_body", PIPE_RADIUS * 2, branch_body_length), x=-BRANCH_PIPE_LENGTH / 2, z=MAIN_PIPE_LENGTH / 2, ry=90)
branch_chamfer = s3d.at(s3d.cone("branch_chamfer", PIPE_RADIUS * 2, CHAMFER_SIZE, d2=2 * (PIPE_RADIUS - CHAMFER_SIZE)), x=BRANCH_PIPE_LENGTH / 2 - CHAMFER_SIZE, z=MAIN_PIPE_LENGTH / 2, ry=90)
s3d.join(main_pipe, branch_body, branch_chamfer)
ribs = s3d.at(s3d.box("ribs", RIB_DEPTH, RIB_THICKNESS, RIB_AXIAL_LENGTH), on=s3d.ring(RIB_COUNT, PIPE_RADIUS + RIB_DEPTH / 2 - OVERLAP), z=(MAIN_PIPE_LENGTH - RIB_AXIAL_LENGTH) / 2)
s3d.join(main_pipe, ribs)