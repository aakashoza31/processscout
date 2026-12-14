import sand3d as s3d

BACK_X = 5.0
ARM_LENGTH = 55.0
ARM_THICKNESS = 5.0
OVERALL_HEIGHT = 90.0
EXTRUSION_DEPTH = 35.0
EXTRUSION_OFFSET = 25.4
HOLE_DIAMETER = 12.0
HOLE_X = 17.61

Y_OUTER = OVERALL_HEIGHT / 2.0
Y_INNER = Y_OUTER - ARM_THICKNESS
X_LEFT = -BACK_X
X_RIGHT = ARM_LENGTH

bracket = s3d.extrude("U_bracket", s3d.poly([
    (X_LEFT, -Y_OUTER),
    (X_RIGHT, -Y_OUTER),
    (X_RIGHT, -Y_INNER),
    (0.0, -Y_INNER),
    (0.0, Y_INNER),
    (X_RIGHT, Y_INNER),
    (X_RIGHT, Y_OUTER),
    (X_LEFT, Y_OUTER),
]), EXTRUSION_DEPTH)
s3d.hole(bracket, HOLE_DIAMETER, depth=ARM_THICKNESS, on=s3d.Frame((HOLE_X, -Y_OUTER + ARM_THICKNESS / 2.0, EXTRUSION_DEPTH / 2.0), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(bracket, HOLE_DIAMETER, depth=ARM_THICKNESS, on=s3d.Frame((HOLE_X, Y_OUTER - ARM_THICKNESS / 2.0, EXTRUSION_DEPTH / 2.0), normal=(0, -1, 0), up=(0, 0, 1)))