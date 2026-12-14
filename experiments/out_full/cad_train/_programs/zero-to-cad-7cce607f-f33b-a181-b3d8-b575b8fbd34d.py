import sand3d as s3d

INNER_RADIUS = 30.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
BASE_THICKNESS = 2.0
RIB_HEIGHT = 2.0
HOLE_CIRCLE_RADIUS = 25.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0
EDGE_CHAMFER = 0.5
TOP_FILLET = 0.8

outer_radius = INNER_RADIUS + WALL_THICKNESS + RIB_THICKNESS
top_z = BASE_THICKNESS + RIB_HEIGHT
chamfer_start_z = top_z - EDGE_CHAMFER
ring = s3d.revolve("Ring", [
    (INNER_RADIUS, 0),
    (INNER_RADIUS, BASE_THICKNESS),
    (INNER_RADIUS + WALL_THICKNESS, BASE_THICKNESS),
    (INNER_RADIUS + WALL_THICKNESS, chamfer_start_z),
    s3d.arc(center=(INNER_RADIUS + WALL_THICKNESS + TOP_FILLET, chamfer_start_z - TOP_FILLET), r=TOP_FILLET, start=180, end=90),
    (outer_radius - EDGE_CHAMFER, top_z),
    (outer_radius, chamfer_start_z),
    (outer_radius, 0),
])