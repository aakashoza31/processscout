import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 30.0
FLANGE_WIDTH = 10.0
FLANGE_OVERLAP = 5.0
PLATE_THICKNESS = 8.0
FLANGE_HEIGHT = 5.0
CHAMFER_DIST = 1.0
VENT_HOLE_DIA = 5.0
VENT_HOLE_COUNT = 6
VENT_HOLE_RADIUS = 12.0
RECESS_DIA = 20.0
RECESS_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
inner_flange_radius = outer_radius - FLANGE_OVERLAP

part = s3d.revolve("Part", [
    (inner_radius + CHAMFER_DIST, 0),
    (outer_radius - CHAMFER_DIST, 0),
    (outer_radius, CHAMFER_DIST),
    (outer_radius, PLATE_THICKNESS),
    (outer_radius + FLANGE_WIDTH, PLATE_THICKNESS),
    (outer_radius + FLANGE_WIDTH, PLATE_THICKNESS + FLANGE_HEIGHT - CHAMFER_DIST),
    (outer_radius + FLANGE_WIDTH - CHAMFER_DIST, PLATE_THICKNESS + FLANGE_HEIGHT),
    (inner_flange_radius + CHAMFER_DIST, PLATE_THICKNESS + FLANGE_HEIGHT),
    (inner_flange_radius, PLATE_THICKNESS + FLANGE_HEIGHT - CHAMFER_DIST),
    (inner_flange_radius, PLATE_THICKNESS),
    (inner_radius, PLATE_THICKNESS),
    (inner_radius, CHAMFER_DIST),
])