import sand3d as s3d

CONSTRUCTION_RADIUS = 55.52
X_OUTER = 59.49
Y_INNER = 8.45
X_INNER = 36.09
Y_OUTER = 48.04
EXTRUDE_DEPTH = 50.8
EXTRUDE_OFFSET = 25.4
SIDE_COUNT = 8

shape = s3d.extrude("OctagonalExtrusion", s3d.poly([
    (X_OUTER, -Y_INNER),
    (X_INNER, -Y_OUTER),
    (-Y_INNER, -X_OUTER),
    (-Y_OUTER, -X_INNER),
    (-X_OUTER, Y_INNER),
    (-X_INNER, Y_OUTER),
    (Y_INNER, X_OUTER),
    (Y_OUTER, X_INNER),
]), EXTRUDE_DEPTH)