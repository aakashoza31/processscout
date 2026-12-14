import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
THICKNESS = 12.0
RIB_COUNT = 6
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_RADIUS = 45.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
hub_radius = HUB_DIAMETER / 2
annulus = s3d.revolve("ParametricAnnulus", [(outer_radius - CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, THICKNESS - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, THICKNESS), (hub_radius + CHAMFER_SIZE, THICKNESS), (hub_radius, THICKNESS - CHAMFER_SIZE), (hub_radius, CHAMFER_SIZE), (hub_radius + CHAMFER_SIZE, 0)])