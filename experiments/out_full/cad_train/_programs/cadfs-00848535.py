import sand3d as s3d
INNER_VERTEX_X = 31.18
INNER_VERTEX_Y = 27
OUTER_VERTEX_X = 33.49
OUTER_VERTEX_Y = 29
WALL_HEIGHT = 25
SIDE_COUNT = 6
outer = s3d.extrude("outer", s3d.polygon(SIDE_COUNT, 2 * OUTER_VERTEX_X), WALL_HEIGHT)
inner = s3d.extrude("inner", s3d.polygon(SIDE_COUNT, 2 * INNER_VERTEX_X), WALL_HEIGHT)
s3d.cut(outer, inner)
