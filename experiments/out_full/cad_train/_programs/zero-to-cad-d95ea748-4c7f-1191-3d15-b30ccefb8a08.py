import sand3d as s3d

MAIN_PIPE_DIAMETER = 30.0
BRANCH_PIPE_DIAMETER = 25.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_LENGTH = 50.0
WALL_THICKNESS = 3.0
FLANGE_OUTER_RADIUS = 45.0
FLANGE_THICKNESS = 5.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_PATTERN_RADIUS = 30.0
CHAMFER_SIZE = 2.0

z_offset = FLANGE_OUTER_RADIUS
main_pipe = s3d.at(s3d.cylinder("main pipe", MAIN_PIPE_DIAMETER, MAIN_PIPE_LENGTH), z=FLANGE_THICKNESS)
branch_pipe = s3d.at(s3d.cylinder("branch pipe", BRANCH_PIPE_DIAMETER, BRANCH_LENGTH), x=-BRANCH_LENGTH / 2, ry=90, z=z_offset - BRANCH_PIPE_DIAMETER / 2)
s3d.join(main_pipe, branch_pipe)
main_flange_top = s3d.at(s3d.cylinder("main flange top", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), z=MAIN_PIPE_LENGTH + FLANGE_THICKNESS)
main_flange_bottom = s3d.cylinder("main flange bottom", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS)
branch_flange = s3d.at(s3d.cylinder("branch flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), x=BRANCH_LENGTH / 2, ry=90, z=z_offset)
s3d.join(main_pipe, main_flange_top, main_flange_bottom, branch_flange)

s3d.hole(main_pipe, MAIN_PIPE_DIAMETER - 2 * WALL_THICKNESS, on=(0, 0, z_offset))
s3d.hole(main_pipe, BRANCH_PIPE_DIAMETER - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, z_offset), normal=(1, 0, 0)))
s3d.hole(main_pipe, BOLT_HOLE_DIAMETER, on=[s3d.Frame((0, BOLT_PATTERN_RADIUS, MAIN_PIPE_LENGTH + FLANGE_THICKNESS / 2)), s3d.Frame((0, -BOLT_PATTERN_RADIUS, MAIN_PIPE_LENGTH + FLANGE_THICKNESS / 2)), s3d.Frame((0, BOLT_PATTERN_RADIUS, FLANGE_THICKNESS / 2)), s3d.Frame((0, -BOLT_PATTERN_RADIUS, FLANGE_THICKNESS / 2))])
s3d.hole(main_pipe, BOLT_HOLE_DIAMETER, on=s3d.ring(4, BOLT_PATTERN_RADIUS, on=s3d.Frame((BRANCH_LENGTH / 2 + FLANGE_THICKNESS / 2, 0, z_offset), normal=(1, 0, 0), up=(0, 0, 1))))