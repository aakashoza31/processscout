import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 8.0
RING_HEIGHT = 15.0
GROOVE_DEPTH = 2.0
GROOVE_HEIGHT = 3.0
GROOVE_POSITION = 4.0
CHAMFER = 1.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ring = s3d.revolve("Ring", [(outer_radius, 0), (outer_radius, GROOVE_POSITION), (outer_radius - GROOVE_DEPTH, GROOVE_POSITION), (outer_radius - GROOVE_DEPTH, GROOVE_POSITION + GROOVE_HEIGHT), (outer_radius, GROOVE_POSITION + GROOVE_HEIGHT), (outer_radius, RING_HEIGHT - CHAMFER), (outer_radius - CHAMFER, RING_HEIGHT), (inner_radius + CHAMFER, RING_HEIGHT), (inner_radius, RING_HEIGHT - CHAMFER), (inner_radius, 0)])