import sand3d as s3d
OUTER_DIAMETER = 100.0
INNER_DIAMETER = 50.0
PLATE_THICKNESS = 8.0
SKIRT_WIDTH = 12.0
SKIRT_THICKNESS = 2.0
CENTRAL_HOLE_DIAMETER = 20.0
SKIRT_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING_DEG = 20.0

outer_radius = OUTER_DIAMETER / 2
skirt_inner_radius = outer_radius - SKIRT_WIDTH
profile = [
    (CENTRAL_HOLE_DIAMETER / 2, 0),
    (outer_radius, 0),
    (outer_radius, SKIRT_THICKNESS),
    (skirt_inner_radius, SKIRT_THICKNESS),
    (skirt_inner_radius, PLATE_THICKNESS - CHAMFER_DISTANCE),
    (skirt_inner_radius - CHAMFER_DISTANCE, PLATE_THICKNESS),
    (CENTRAL_HOLE_DIAMETER / 2 + CHAMFER_DISTANCE, PLATE_THICKNESS),
    (CENTRAL_HOLE_DIAMETER / 2, PLATE_THICKNESS - CHAMFER_DISTANCE),
]
washer = s3d.revolve("Washer", profile)
s3d.hole(washer, SKIRT_HOLE_DIAMETER, depth=SKIRT_THICKNESS + 0.1,
         on=s3d.ring(7, outer_radius - SKIRT_WIDTH / 2))