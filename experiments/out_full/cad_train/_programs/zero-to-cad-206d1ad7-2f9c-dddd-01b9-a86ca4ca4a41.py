import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
WALL_THICKNESS = 3.0
CENTRAL_HOLE_DIAMETER = 20.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
RIB_DEPTH = 2.0
RIB_OVERLAP = 0.5
RIB_HEIGHT = THICKNESS
TAP_HOLE_DIAMETER = 3.2
TAP_HOLE_COUNT = 8
TAP_HOLE_PATTERN_RADIUS = (INNER_DIAMETER / 2) + 6.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_center_offset = outer_radius - RIB_DEPTH / 2 + RIB_OVERLAP

ring = s3d.revolve("ring", [(inner_radius, 0), (outer_radius, 0), (outer_radius, THICKNESS - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, THICKNESS), (inner_radius + CHAMFER_SIZE, THICKNESS), (inner_radius, THICKNESS - CHAMFER_SIZE)])
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_center_offset), z=-RIB_HEIGHT / 2)
s3d.join(ring, ribs)