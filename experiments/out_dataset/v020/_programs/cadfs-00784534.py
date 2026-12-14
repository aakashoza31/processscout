import sand3d as s3d

X_HIGH = 74.14
Y_HIGH = 71.27
X_LOW = 21.55
Y_LOW = -19.15
OFFSET = 25.4
THICKNESS = 2.54

outline = s3d.spline([(0, 0), (X_HIGH, Y_HIGH), (X_HIGH, 0), (X_LOW, Y_LOW)], closed=True)
part = s3d.extrude("Extruded spline", outline, THICKNESS)
s3d.at(part, x=-X_HIGH / 2, y=-(Y_HIGH + Y_LOW) / 2, z=OFFSET)