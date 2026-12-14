import sand3d as s3d
DEPTH = 6.2
INNER_RADIUS = 7.51
OUTER_RADIUS = 9.53
# INNER_HEX_VERTICES: measured inner outline corners, rounded to 0.01 mm.
inner_hex_vertices = [
    (-4.86, 5.72),
    (2.53, 7.07),
    (7.38, 1.34),
    (4.86, -5.72),
    (-2.53, -7.07),
    (-7.38, -1.34),
]
# OUTER_HEX_VERTICES: measured outer outline corners, rounded to 0.01 mm.
outer_hex_vertices = [
    (-6.38, 7.08),
    (2.94, 9.06),
    (9.32, 1.99),
    (6.38, -7.08),
    (-2.94, -9.06),
    (-9.32, -1.99),
]
outer = s3d.extrude("HexagonalRing", s3d.poly(outer_hex_vertices), DEPTH)
inner_tool = s3d.extrude("inner opening", s3d.poly(inner_hex_vertices), DEPTH)
s3d.cut(outer, inner_tool)