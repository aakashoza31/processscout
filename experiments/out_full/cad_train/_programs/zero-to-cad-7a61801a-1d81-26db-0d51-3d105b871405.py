import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 4.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 15.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_radius = outer_radius - GROOVE_DEPTH
groove_bottom = (HEIGHT - GROOVE_WIDTH) / 2
groove_top = groove_bottom + GROOVE_WIDTH

shell = s3d.revolve("ParametricShell", [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, HEIGHT - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, HEIGHT),
    (inner_radius + CHAMFER_SIZE, HEIGHT),
    (inner_radius, HEIGHT - CHAMFER_SIZE),
    (inner_radius, groove_top),
    (groove_radius, groove_top),
    (groove_radius, groove_bottom),
    (inner_radius, groove_bottom),
])