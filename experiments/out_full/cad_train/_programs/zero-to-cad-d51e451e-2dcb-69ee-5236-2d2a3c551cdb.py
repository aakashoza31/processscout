import sand3d as s3d

MAIN_PIPE_DIAMETER = 40.0
BRANCH_PIPE_DIAMETER = 30.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_PIPE_LENGTH = 50.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 4.0
SLOT_CENTER_Z = MAIN_PIPE_LENGTH * 0.5
NUT_HOLE_DIAMETER = 10.0
NUT_HOLE_DEPTH = 6.0
COUNTERBORE_DIAMETER = 18.0
COUNTERBORE_DEPTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

x_offset = -(BRANCH_PIPE_LENGTH - MAIN_PIPE_DIAMETER)
main_pipe = s3d.at(s3d.cylinder("Main pipe", MAIN_PIPE_DIAMETER, MAIN_PIPE_LENGTH), x=x_offset)
branch = s3d.at(s3d.cylinder("Branch pipe", BRANCH_PIPE_DIAMETER, BRANCH_PIPE_LENGTH), x=x_offset, z=MAIN_PIPE_DIAMETER / 2, ry=90)
tee = s3d.join(main_pipe, branch)
s3d.fillet(tee, FILLET_RADIUS, edges="all")
slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), x=MAIN_PIPE_DIAMETER / 2 - SLOT_DEPTH / 2 + x_offset + SLOT_DEPTH / 2, z=SLOT_CENTER_Z - SLOT_LENGTH / 2)
s3d.cut(tee, slot)
s3d.chamfer(tee, CHAMFER_DISTANCE, edges="all", angle=1.0)