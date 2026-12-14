import sand3d as s3d

PLATE_DIAMETER = 95.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 30.0
CHAMFER_DISTANCE = 0.8

plate_radius = PLATE_DIAMETER / 2
hole_radius = CENTRAL_HOLE_DIAMETER / 2
outer_bevel_radius = plate_radius - CHAMFER_DISTANCE
inner_bevel_radius = hole_radius + CHAMFER_DISTANCE
profile = [
    (outer_bevel_radius, 0),
    (plate_radius, CHAMFER_DISTANCE),
    (plate_radius, PLATE_THICKNESS - CHAMFER_DISTANCE),
    (outer_bevel_radius, PLATE_THICKNESS),
    (inner_bevel_radius, PLATE_THICKNESS),
    (hole_radius, PLATE_THICKNESS - CHAMFER_DISTANCE),
    (hole_radius, CHAMFER_DISTANCE),
    (inner_bevel_radius, 0),
]
plate = s3d.revolve("plate", profile)