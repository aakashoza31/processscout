import sand3d as s3d

INNER_X = 45.83
INNER_Y = 39.6875
OUTER_X = 51.69
OUTER_Y = 44.7675
DEPTH = 111.125

outer = s3d.extrude("HexagonalTube", [(-OUTER_X, 0), (-OUTER_X / 2, OUTER_Y), (OUTER_X / 2, OUTER_Y), (OUTER_X, 0), (OUTER_X / 2, -OUTER_Y), (-OUTER_X / 2, -OUTER_Y)], DEPTH)
inner = s3d.extrude("inner", [(-INNER_X, 0), (-INNER_X / 2, INNER_Y), (INNER_X / 2, INNER_Y), (INNER_X, 0), (INNER_X / 2, -INNER_Y), (-INNER_X / 2, -INNER_Y)], DEPTH)
s3d.cut(outer, inner)