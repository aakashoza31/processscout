import sand3d as s3d

X_LEFT = -157.03
X_RIGHT = 147.77
Y_BOTTOM = -101.0
Y_TOP = 102.2
PLATE_DEPTH = 12.0
MOUNTING_HOLE_RADIUS = 6.35
CENTER_HOLE_DIAMETER = 5.0

PLATE_WIDTH = X_RIGHT - X_LEFT
PLATE_HEIGHT = Y_TOP - Y_BOTTOM

# Mounting-hole centres, relative to the centred plate origin, in millimetres.
MOUNTING_HOLE_CENTRES = [(55.43, -30.86), (55.43, -45.05), (-46.17, 43.85), (-46.17, 29.88), (124.23, -84.87), (-130.80, 82.48)]
# Centre-hole location relative to the centred plate origin, in millimetres.
CENTRE_HOLE_CENTRE = (4.63, -0.60)

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(plate, 2 * MOUNTING_HOLE_RADIUS, on=MOUNTING_HOLE_CENTRES)
s3d.hole(plate, CENTER_HOLE_DIAMETER, on=CENTRE_HOLE_CENTRE)