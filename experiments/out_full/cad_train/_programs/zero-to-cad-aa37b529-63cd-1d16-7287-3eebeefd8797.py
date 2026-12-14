import sand3d as s3d

PIPE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 3.0
V_DEPTH = 2.5
V_WIDTH = 10.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
pipe = s3d.cylinder("pipe", 2 * OUTER_RADIUS, PIPE_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, PIPE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(pipe, cavity)
groove = s3d.at(s3d.box("v_groove", V_DEPTH, V_WIDTH, PIPE_LENGTH), x=INNER_RADIUS - V_DEPTH / 2, z=-PIPE_LENGTH / 2)
s3d.cut(pipe, groove)