import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 3.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 6.0
HOLE_RADIUS = 20.0
NUM_HOLES = 4
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_outer_radius = inner_radius + GROOVE_WIDTH
cap = s3d.revolve("cap", [(outer_radius, CHAMFER_SIZE), (outer_radius, CAP_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, CAP_HEIGHT), (groove_outer_radius, CAP_HEIGHT), (groove_outer_radius, CAP_HEIGHT - GROOVE_DEPTH), (inner_radius, CAP_HEIGHT - GROOVE_DEPTH), (inner_radius, CHAMFER_SIZE), (inner_radius + CHAMFER_SIZE, 0), (outer_radius - CHAMFER_SIZE, 0)])