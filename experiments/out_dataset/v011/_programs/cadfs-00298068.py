import sand3d as s3d

X_LEFT = -57.57
X_RIGHT = 7.43
Y_BOTTOM = -18.42
Y_TOP = 16.58
THICKNESS = 40.0
SLOPE_START_Y = -1.58
HOLE_X = -7.57
HOLE_Y = 15.0
HOLE_DIAMETER = 10.0

x_shift = -(X_LEFT + X_RIGHT) / 2
y_shift = -(Y_BOTTOM + Y_TOP) / 2
body = s3d.extrude("Wedge", s3d.poly([(X_LEFT + x_shift, Y_BOTTOM + y_shift), (X_RIGHT + x_shift, Y_BOTTOM + y_shift), (X_RIGHT + x_shift, Y_TOP + y_shift), (X_LEFT + x_shift, SLOPE_START_Y + y_shift)]), THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((HOLE_X + x_shift, HOLE_Y + y_shift, 0))])