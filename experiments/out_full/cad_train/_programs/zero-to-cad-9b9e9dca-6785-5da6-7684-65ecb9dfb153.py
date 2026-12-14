import sand3d as s3d
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
RING_HEIGHT = 5.0
RIB_OVERLAP = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
CENTRAL_HOLE_DIAMETER = 8.0
CBORE_DIAMETER = 12.0
CBORE_DEPTH = 2.0
CHAMFER = 0.5

rib_inner_radius = OUTER_RADIUS - RIB_OVERLAP
rib_outer_radius = OUTER_RADIUS + RIB_THICKNESS
rib_top = RING_HEIGHT + RIB_HEIGHT
ring = s3d.revolve("Ring", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, RING_HEIGHT), (rib_outer_radius, RING_HEIGHT), (rib_outer_radius, rib_top - CHAMFER), (rib_outer_radius - CHAMFER, rib_top), (rib_inner_radius + CHAMFER, rib_top), (rib_inner_radius, rib_top - CHAMFER), (rib_inner_radius, RING_HEIGHT), (INNER_RADIUS, RING_HEIGHT)])