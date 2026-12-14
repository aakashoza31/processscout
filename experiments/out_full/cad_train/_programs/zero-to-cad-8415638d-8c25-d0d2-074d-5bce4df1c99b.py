import sand3d as s3d

PIPE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
DENT_WIDTH = 12.0
DENT_DEPTH = 5.0
DENT_HEIGHT = 30.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

pipe = s3d.cylinder("Pipe", 2 * OUTER_RADIUS, PIPE_LENGTH)
inner = s3d.at(s3d.cylinder("inner cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), PIPE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(pipe, inner)
dent = s3d.box("dent cutter", DENT_DEPTH + WALL_THICKNESS, DENT_WIDTH, DENT_HEIGHT)
dent = s3d.at(dent, x=OUTER_RADIUS - DENT_DEPTH / 2 + WALL_THICKNESS / 2)
s3d.cut(pipe, dent)
s3d.hole(pipe, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0, PIPE_LENGTH / 2), (HOLE_SPACING / 2, 0, PIPE_LENGTH / 2)])