import sand3d as s3d

OUTER_X = 62.6
OUTER_Y = 25.93
THICKNESS = 3
VERTEX_COUNT = 8

profile = s3d.poly([
    (OUTER_X, -OUTER_Y),
    (OUTER_Y, -OUTER_X),
    (-OUTER_Y, -OUTER_X),
    (-OUTER_X, -OUTER_Y),
    (-OUTER_X, OUTER_Y),
    (-OUTER_Y, OUTER_X),
    (OUTER_Y, OUTER_X),
    (OUTER_X, OUTER_Y),
])
part = s3d.extrude("OctagonalExtrusion", profile, THICKNESS)