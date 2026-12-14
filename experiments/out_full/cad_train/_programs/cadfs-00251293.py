import sand3d as s3d

X_MIN = 10.1
X_MAX = 45.02
Z_MIN = 10.1
Z_MAX = 11.69
PLATE_WIDTH = 7.9375
HOLE_RADIUS = 1.4097
PLATE_LENGTH = X_MAX - X_MIN
PLATE_THICKNESS = Z_MAX - Z_MIN
HOLE_DIAMETER = 2 * HOLE_RADIUS
HOLE_PITCH = 41.05 - 14.07

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
plate = s3d.transform(plate, rx=90, y=PLATE_THICKNESS / 2, z=PLATE_WIDTH / 2)
hole_frame = s3d.Frame((0, PLATE_THICKNESS / 2, PLATE_WIDTH / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH, 0, on=hole_frame))