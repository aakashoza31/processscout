import sand3d as s3d

X_HALF = 3556
Y_HALF = 5232.4
EXTRUDE_DEPTH = 127

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(2 * X_HALF, 2 * Y_HALF), EXTRUDE_DEPTH)