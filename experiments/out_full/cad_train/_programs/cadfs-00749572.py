import sand3d as s3d

OUTER_RADIUS = 42.5
ROOT_RADIUS = 37.5
TOOTH_COUNT = 20
PLATE_THICKNESS = 10.0
EXTRUSION_OFFSET = 25.0
SMALL_HOLE_RADIUS = 1.5
SMALL_HOLE_Y = -40.0
LOWER_CUT_RADIUS = 10.0
LOWER_CUT_Y = -10.0

# The source occupies z=-25..-15; place the extrusion at the origin instead.
plate = s3d.extrude("Toothed plate", s3d.circle(2 * OUTER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * LOWER_CUT_RADIUS, on=(0, LOWER_CUT_Y))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(0, SMALL_HOLE_Y))