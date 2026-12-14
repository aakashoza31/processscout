import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 8.0
INNER_DIAMETER = 30.0
RIB_WIDTH = 6.0
FLANGE_HEIGHT = 4.0
THREAD_DIAMETER = 10.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
profile = [(outer_radius, 0), (outer_radius, BASE_THICKNESS - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, BASE_THICKNESS), (inner_radius + CHAMFER_SIZE, BASE_THICKNESS), (inner_radius, BASE_THICKNESS - CHAMFER_SIZE), (inner_radius, 0)]
disc = s3d.revolve("ParametricDisc", profile)