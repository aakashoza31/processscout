import sand3d as s3d

X_MIN = -55.85
X_MAX = 47.14
Y_MIN = -21.51
Y_MAX = 34.22
DEPTH = 95.52
CHAMFER_WIDTH = 12.7

plate = s3d.extrude("ExtrudedChamferedRectangle", s3d.poly([
    (X_MIN, Y_MIN + CHAMFER_WIDTH),
    (X_MIN + CHAMFER_WIDTH, Y_MIN),
    (X_MAX - CHAMFER_WIDTH, Y_MIN),
    (X_MAX, Y_MIN + CHAMFER_WIDTH),
    (X_MAX, Y_MAX - CHAMFER_WIDTH),
    (X_MAX - CHAMFER_WIDTH, Y_MAX),
    (X_MIN, Y_MAX),
]), DEPTH)
s3d.at(plate, x=(X_MIN + X_MAX) / 2, y=(Y_MIN + Y_MAX) / 2)