import sand3d as s3d

CONDUIT_OUTER_RADIUS = 30.0
CONDUIT_LENGTH = 80.0
INLET_RADIUS = 20.0
TAPER_LENGTH = 15.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 20.0
CHAMFER_DISTANCE = 1.0

inner_inlet_radius = INLET_RADIUS - WALL_THICKNESS
inner_outer_radius = CONDUIT_OUTER_RADIUS - WALL_THICKNESS
rib_outer_radius = CONDUIT_OUTER_RADIUS + RIB_HEIGHT
rib_bottom = CONDUIT_LENGTH / 2 - RIB_WIDTH / 2
rib_top = rib_bottom + RIB_WIDTH

conduit = s3d.revolve("conduit", [(INLET_RADIUS, 0), (CONDUIT_OUTER_RADIUS, TAPER_LENGTH), (CONDUIT_OUTER_RADIUS, rib_bottom), (rib_outer_radius, rib_bottom), (rib_outer_radius, rib_top), (CONDUIT_OUTER_RADIUS, rib_top), (CONDUIT_OUTER_RADIUS, CONDUIT_LENGTH), (inner_outer_radius, CONDUIT_LENGTH), (inner_outer_radius, TAPER_LENGTH), (inner_inlet_radius, 0)])
s3d.chamfer(conduit, CHAMFER_DISTANCE, angle=1.0)