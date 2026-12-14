import sand3d as s3d

PLATE_HALF_WIDTH = 100
PLATE_WIDTH = 2 * PLATE_HALF_WIDTH
PLATE_THICKNESS = 10
CORNER_RADIUS = 5
PIN_RADIUS = 5
PIN_LENGTH = 25

plate = s3d.extrude("Plate with pins", s3d.rect(PLATE_WIDTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
# The source specifies these four non-patterned pin-centre coordinates in mm.
PIN_CENTRES = [(-61.41, 40, PLATE_THICKNESS), (-26.41, 40, PLATE_THICKNESS), (23.59, 40, PLATE_THICKNESS), (20.52, -30, PLATE_THICKNESS)]
pins = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_LENGTH), on=[s3d.Frame(point) for point in PIN_CENTRES])
s3d.join(plate, pins)