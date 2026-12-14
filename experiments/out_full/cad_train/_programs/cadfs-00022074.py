import sand3d as s3d

X_MIN = -30.3
X_MAX = 109.7
Y_MIN = -44.34
Y_MAX = 15.66
PLATE_DEPTH = 5.0
HOLE_DIAMETER = 3.0

plate = s3d.extrude("Plate", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN), PLATE_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=[(-30.0, 0.0), (30.0, 0.0), (0.0, -0.174)])