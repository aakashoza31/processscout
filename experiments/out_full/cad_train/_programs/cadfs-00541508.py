import sand3d as s3d

OUTER_SIZE = 17.78
WALL_THICKNESS = 2.54
INNER_SIZE = OUTER_SIZE - 2 * WALL_THICKNESS
HEIGHT = 25.4

outer = s3d.extrude("SquareTube", s3d.rect(OUTER_SIZE, OUTER_SIZE), HEIGHT)
inner = s3d.at(s3d.extrude("opening tool", s3d.rect(INNER_SIZE, INNER_SIZE), HEIGHT))
s3d.cut(outer, inner)