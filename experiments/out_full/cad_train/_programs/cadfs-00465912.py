import sand3d as s3d

OUTER_HALF_WIDTH = 15.875
INNER_HALF_WIDTH = 12.7
LENGTH = 38.1

outer = s3d.extrude("square tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), LENGTH)
bore = s3d.extrude("square bore tool", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), 3 * LENGTH)
bore = s3d.at(bore, z=-LENGTH)
s3d.cut(outer, bore)