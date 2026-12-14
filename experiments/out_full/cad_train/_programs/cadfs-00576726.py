import sand3d as s3d

X_LEFT = -78.05
X_RIGHT = 74.35
Y_BOTTOM = -26.25
Y_TOP = 24.55
X_PARTITION_TOP = 23.55
X_PARTITION_BOTTOM = -27.25
Y_PARTITION = -0.851
FIRST_DEPTH = 50.8
SECOND_DEPTH = 76.2
START_OFFSET = 25.4

x_shift = -(X_LEFT + X_RIGHT) / 2
y_shift = -(Y_BOTTOM + Y_TOP) / 2
right = s3d.extrude("RightExtrusion", s3d.poly([
    (X_PARTITION_BOTTOM + x_shift, Y_BOTTOM + y_shift),
    (X_RIGHT + x_shift, Y_BOTTOM + y_shift),
    (X_RIGHT + x_shift, Y_TOP + y_shift),
    (X_PARTITION_TOP + x_shift, Y_TOP + y_shift),
    (X_PARTITION_TOP + x_shift, Y_PARTITION + y_shift),
    (X_PARTITION_BOTTOM + x_shift, Y_PARTITION + y_shift),
]), FIRST_DEPTH)
left = s3d.extrude("LeftExtrusion", s3d.poly([
    (X_LEFT + x_shift, Y_BOTTOM + y_shift),
    (X_PARTITION_BOTTOM + x_shift, Y_BOTTOM + y_shift),
    (X_PARTITION_BOTTOM + x_shift, Y_PARTITION + y_shift),
    (X_PARTITION_TOP + x_shift, Y_PARTITION + y_shift),
    (X_PARTITION_TOP + x_shift, Y_TOP + y_shift),
    (X_LEFT + x_shift, Y_TOP + y_shift),
]), SECOND_DEPTH)
s3d.join(right, left)