import sand3d as s3d

MAIN_PIPE_DIAMETER = 20.0
BRANCH_PIPE_DIAMETER = 15.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_PIPE_LENGTH = 40.0
GUSSET_THICKNESS = 6.0
GUSSET_WIDTH = 30.0
GUSSET_HEIGHT = 20.0
CLEARANCE_HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 1.0
OVERLAP = 0.5

GUSSET_OFFSET = MAIN_PIPE_DIAMETER / 2 + GUSSET_WIDTH / 2 - OVERLAP
CUTTER_EXTRA_DEPTH = GUSSET_WIDTH
CUTTER_DEPTH = GUSSET_WIDTH + CUTTER_EXTRA_DEPTH

main_pipe = s3d.cylinder("main pipe", MAIN_PIPE_DIAMETER, MAIN_PIPE_LENGTH)
branch_pipe = s3d.cylinder("branch pipe", BRANCH_PIPE_DIAMETER, BRANCH_PIPE_LENGTH)
branch_pipe = s3d.at(branch_pipe, x=-BRANCH_PIPE_LENGTH / 2, ry=90, z=MAIN_PIPE_LENGTH / 2)
s3d.join(main_pipe, branch_pipe)

def gusset(side):
    block_center_y = side * GUSSET_OFFSET
    block = s3d.box("gusset", GUSSET_THICKNESS, GUSSET_WIDTH, GUSSET_HEIGHT)
    block = s3d.at(block, y=block_center_y, z=MAIN_PIPE_LENGTH / 2 - GUSSET_HEIGHT / 2)
    s3d.hole(block, CLEARANCE_HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.Frame((0, block_center_y + side * GUSSET_WIDTH / 2, MAIN_PIPE_LENGTH / 2), normal=(0, -side, 0)))
    return block

gussets = [gusset(1), gusset(-1)]
s3d.join(main_pipe, gussets)
