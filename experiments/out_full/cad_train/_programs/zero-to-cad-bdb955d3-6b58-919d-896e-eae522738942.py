import sand3d as s3d
OUTER_DIAMETER = 80
TOTAL_HEIGHT = 10
WALL_THICKNESS = 3
CENTRAL_HOLE_DIAMETER = 12
RIB_HEIGHT = 2
RIB_WIDTH = 4
FILLET_RADIUS = 0.2

outer_radius = OUTER_DIAMETER / 2
inner_cavity_radius = outer_radius - WALL_THICKNESS
rib_inner_radius = inner_cavity_radius
rib_outer_radius = rib_inner_radius + RIB_WIDTH
rib_bottom = TOTAL_HEIGHT / 2 - RIB_HEIGHT / 2
rib_top = rib_bottom + RIB_HEIGHT

ring = s3d.revolve("ParametricRing", [(inner_cavity_radius, 0), (outer_radius, 0), (outer_radius, rib_bottom), (rib_outer_radius, rib_bottom), (rib_outer_radius, rib_top), (outer_radius, rib_top), (outer_radius, TOTAL_HEIGHT), (inner_cavity_radius, TOTAL_HEIGHT)])
s3d.fillet(ring, FILLET_RADIUS, edges="all")