import sand3d as s3d

HALF_LENGTH = 50.8
HALF_HEIGHT = 20.32
THICKNESS = 9.525
HOLE_RADIUS = 1.27
HOLE_Y = -4.6

plate = s3d.box("Body", 2 * HALF_LENGTH, 2 * HALF_HEIGHT, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-40.2, HOLE_Y), (0, HOLE_Y), (39.94, HOLE_Y)])