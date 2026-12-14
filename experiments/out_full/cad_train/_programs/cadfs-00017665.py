import sand3d as s3d

OUTER_DIAMETER = 355.6
THICKNESS = 12.7
RECESS_DIAMETER = 254.0
RECESS_DEPTH = 1.27
HOLE_DIAMETER = 8.3312
COUNTERSINK_DIAMETER = 19.05
COUNTERSINK_ANGLE = 90
OUTER_CHAMFER_WIDTH = 1.27

outer_radius = OUTER_DIAMETER / 2
recess_radius = RECESS_DIAMETER / 2
hole_radius = HOLE_DIAMETER / 2
countersink_radius = COUNTERSINK_DIAMETER / 2
countersink_depth = (countersink_radius - hole_radius)
recess_floor_z = THICKNESS - RECESS_DEPTH

s3d.revolve("ParametricCountersunkDisk", [
    (hole_radius, 0),
    (outer_radius - OUTER_CHAMFER_WIDTH, 0),
    (outer_radius, OUTER_CHAMFER_WIDTH),
    (outer_radius, THICKNESS - OUTER_CHAMFER_WIDTH),
    (outer_radius - OUTER_CHAMFER_WIDTH, THICKNESS),
    (recess_radius, THICKNESS),
    (recess_radius, recess_floor_z),
    (countersink_radius, recess_floor_z),
    (hole_radius, recess_floor_z - countersink_depth),
])