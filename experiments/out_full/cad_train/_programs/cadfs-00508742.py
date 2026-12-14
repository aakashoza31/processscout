import sand3d as s3d

INNER_X = 6.4135
INNER_SIDE_Y = 3.7
INNER_TIP_Y = 2.0 * INNER_SIDE_Y
OUTER_X = 10.2235
OUTER_SIDE_Y = 5.9
OUTER_TIP_Y = 2.0 * OUTER_SIDE_Y
DEPTH = 6.35

ring_outer = s3d.extrude("HexagonalRing", s3d.poly([(OUTER_X, OUTER_SIDE_Y), (0, OUTER_TIP_Y), (-OUTER_X, OUTER_SIDE_Y), (-OUTER_X, -OUTER_SIDE_Y), (0, -OUTER_TIP_Y), (OUTER_X, -OUTER_SIDE_Y)]), DEPTH)
inner_tool = s3d.extrude("inner_tool", s3d.poly([(INNER_X, INNER_SIDE_Y), (0, INNER_TIP_Y), (-INNER_X, INNER_SIDE_Y), (-INNER_X, -INNER_SIDE_Y), (0, -INNER_TIP_Y), (INNER_X, -INNER_SIDE_Y)]), DEPTH)
s3d.cut(ring_outer, inner_tool)