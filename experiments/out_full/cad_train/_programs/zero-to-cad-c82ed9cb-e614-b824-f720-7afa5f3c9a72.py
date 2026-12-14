import sand3d as s3d

PIPE_OUTER_DIA = 30.0
PIPE_WALL_THICKNESS = 3.0
PIPE_INNER_DIA = PIPE_OUTER_DIA - 2 * PIPE_WALL_THICKNESS
UNION_LENGTH = 40.0
BRANCH_LENGTH = 30.0
FLANGE_OUTER_DIA = 70.0
FLANGE_THICKNESS = 5.0
SEALING_GROOVE_DIA = PIPE_INNER_DIA - 2.0
SEALING_GROOVE_DEPTH = 1.5
FILLET_RADIUS = 2.0
SHELL_THICKNESS = 2.0

main = s3d.cylinder("Main body", PIPE_OUTER_DIA, UNION_LENGTH)
s3d.fillet(main, FILLET_RADIUS, edges="top")
flange = s3d.at(s3d.cylinder("Flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS), z=UNION_LENGTH)
s3d.join(main, flange)
branch = s3d.at(s3d.cylinder("Branch", PIPE_OUTER_DIA, BRANCH_LENGTH), x=0, z=UNION_LENGTH / 2, ry=90)
s3d.join(main, branch)
groove_length = SEALING_GROOVE_DEPTH + SHELL_THICKNESS
groove = s3d.at(s3d.cylinder("Groove cutter", SEALING_GROOVE_DIA, groove_length), z=UNION_LENGTH + FLANGE_THICKNESS - groove_length / 2)
s3d.cut(main, groove)
main_bore = s3d.at(s3d.cylinder("Main passage cutter", PIPE_INNER_DIA, UNION_LENGTH + 2 * SHELL_THICKNESS), z=UNION_LENGTH / 2)
s3d.cut(main, main_bore)
branch_bore = s3d.at(s3d.cylinder("Branch passage cutter", PIPE_INNER_DIA, BRANCH_LENGTH + 2 * SHELL_THICKNESS), x=-SHELL_THICKNESS, z=UNION_LENGTH / 2, ry=90)
s3d.cut(main, branch_bore)