import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 5.0
HEIGHT = 80.0
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 4.0
DRAIN_HOLE_DIAMETER = 10.0
CHAMFER_SIZE = 1.0

reservoir = s3d.cylinder("Reservoir", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(reservoir, cavity)
groove = s3d.at(s3d.box("Groove", GROOVE_DEPTH + WALL_THICKNESS + CHAMFER_SIZE, GROOVE_WIDTH, HEIGHT + 2 * (WALL_THICKNESS + CHAMFER_SIZE)), x=OUTER_RADIUS - GROOVE_DEPTH / 2, z=-(WALL_THICKNESS + CHAMFER_SIZE))
s3d.cut(reservoir, groove)
s3d.hole(reservoir, DRAIN_HOLE_DIAMETER)