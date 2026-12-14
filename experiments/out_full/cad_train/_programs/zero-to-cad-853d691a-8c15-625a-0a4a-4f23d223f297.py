import sand3d as s3d

PIPE_OUTER_DIAMETER = 80.0
PIPE_INNER_DIAMETER = 70.0
FLANGE_THICKNESS = 10.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 3.0
BOLT_HOLE_DIAMETER = 6.0
BOLT_CIRCLE_DIAMETER = 60.0
BOLT_COUNT = 6
CHAMFER_SIZE = 1.0

pipe_outer_radius = PIPE_OUTER_DIAMETER / 2
pipe_inner_radius = PIPE_INNER_DIAMETER / 2
top_height = FLANGE_THICKNESS + LIP_HEIGHT
chamfer_start_height = top_height - CHAMFER_SIZE
chamfered_outer_radius = pipe_outer_radius + LIP_THICKNESS - CHAMFER_SIZE
chamfered_inner_radius = pipe_inner_radius + LIP_THICKNESS + CHAMFER_SIZE

flanged_pipe = s3d.revolve("flanged_pipe", [(pipe_inner_radius, 0), (pipe_outer_radius, 0), (pipe_outer_radius, FLANGE_THICKNESS), (pipe_outer_radius + LIP_THICKNESS, FLANGE_THICKNESS), (pipe_outer_radius + LIP_THICKNESS, chamfer_start_height), (chamfered_outer_radius, top_height), (chamfered_inner_radius, top_height), (pipe_inner_radius + LIP_THICKNESS, chamfer_start_height), (pipe_inner_radius + LIP_THICKNESS, 0)])