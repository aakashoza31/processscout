import sand3d as s3d

X_MIN = -101.41
X_MAX = 98.59
Y_MIN = -95.2
Y_MAX = 104.8
PLATE_THICKNESS = 3.2
HOLE_RADIUS = 7.5
PLATE_WIDTH = X_MAX - X_MIN
PLATE_HEIGHT = Y_MAX - Y_MIN
# Four measured hole centres relative to the plate centre, in millimetres, rounded to 0.01.
HOLE_CENTRES = [(-75, 82.65), (75, 82.65), (75, -86.99), (-75, -88.13)]
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES)