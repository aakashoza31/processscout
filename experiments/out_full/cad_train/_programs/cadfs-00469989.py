import sand3d as s3d

OUTER_WIDTH = 56.74
OUTER_HEIGHT = 27.07
OUTER_RADIUS = 5.0
INNER_WIDTH = 30.0
INNER_HEIGHT = 15.0
INNER_RADIUS = 5.0
PART_DEPTH = 15.0
BOOLEAN_MARGIN = 1.0

part = s3d.extrude("Part", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS), PART_DEPTH)
opening = s3d.extrude("OpeningCutter", s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_RADIUS), PART_DEPTH + 2 * BOOLEAN_MARGIN)
opening = s3d.at(opening, z=-BOOLEAN_MARGIN)
s3d.cut(part, opening)
