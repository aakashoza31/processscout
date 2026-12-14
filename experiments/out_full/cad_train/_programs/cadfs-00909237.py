import sand3d as s3d
OUTER_HALF = 25.4
INNER_HALF = 22.225
EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 25.4
OUTER_SIZE = 2 * OUTER_HALF
INNER_SIZE = 2 * INNER_HALF
ring = s3d.extrude("ExtrudedSquareRing", s3d.rect(OUTER_SIZE, OUTER_SIZE), EXTRUDE_DEPTH)
opening = s3d.extrude("square opening", s3d.rect(INNER_SIZE, INNER_SIZE), EXTRUDE_DEPTH)
s3d.cut(ring, opening)
