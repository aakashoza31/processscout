import sand3d as s3d

X_MIN = -24.58
X_MAX = 39.54
Y_MIN = -26.09
Y_MAX = 42.59
PLATE_DEPTH = 25
PLATE_OFFSET = 25
HOLE_X = 11.03
HOLE_Z = 11.13
HOLE_RADIUS = 9.69

plate = s3d.box("Plate", X_MAX - X_MIN, Y_MAX - Y_MIN, PLATE_DEPTH)
hole_frame = s3d.Frame((HOLE_X - (X_MIN + X_MAX) / 2, 0, HOLE_Z), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frame)