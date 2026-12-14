import sand3d as s3d
OUTER_HALF_WIDTH = 71.4375
INNER_HALF_WIDTH = 46.0375
INNER_FLAT_HALF_WIDTH = 25.7175
CORNER_RADIUS = INNER_HALF_WIDTH - INNER_FLAT_HALF_WIDTH
DEPTH = 190.5
OFFSET = 25.4
body = s3d.extrude("Body", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), DEPTH)
opening = s3d.extrude("Opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=CORNER_RADIUS), DEPTH)
s3d.cut(body, s3d.at(opening, z=0))
s3d.at(body, z=0)