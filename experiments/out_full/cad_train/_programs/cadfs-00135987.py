import sand3d as s3d
OUTER_W = 103.97
OUTER_D = 111.73
WALL = 5.08
DEPTH = 304.8
CHAMFER_WIDTH = 4.0
OUTER_RADIUS = 5.08
INNER_RADIUS = 2.54
outer = s3d.extrude("Tube", s3d.rect(OUTER_W, OUTER_D, r=OUTER_RADIUS), DEPTH)
inner = s3d.extrude("opening", s3d.rect(OUTER_W - 2 * WALL, OUTER_D - 2 * WALL, r=INNER_RADIUS), DEPTH)
s3d.cut(outer, inner)
