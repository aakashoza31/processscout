import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
BLOCK_HEIGHT = 30.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 3.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 10.0
HOLE_ROWS = 2
HOLES_PER_ROW = 5
MARGIN = 2.0

base = s3d.cylinder("base", OUTER_DIAMETER, BLOCK_HEIGHT)
s3d.hole(base, INNER_DIAMETER)
groove_outer = s3d.cylinder("groove outer", OUTER_DIAMETER - GROOVE_DEPTH + GROOVE_WIDTH, GROOVE_DEPTH)
groove_inner = s3d.cylinder("groove inner", OUTER_DIAMETER - GROOVE_DEPTH - GROOVE_WIDTH, GROOVE_DEPTH + 2)
groove = s3d.cut(groove_outer, groove_inner)
s3d.cut(base, groove)
hole_points = [(-20, -5), (-10, -5), (0, -5), (10, -5), (20, -5), (-20, 5), (-10, 5), (0, 5), (10, 5), (20, 5)]
s3d.hole(base, HOLE_DIAMETER, on=hole_points)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")