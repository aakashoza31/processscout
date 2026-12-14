import sand3d as s3d

OUTER_WIDTH = 13.8
BODY_DEPTH = 9.0
THROUGH_OPENING_WIDTH = 5.4
COUNTERBORE_WIDTH = 11.4
COUNTERBORE_DEPTH = 6.0
CUTTER_EXTRA = 1.0

body = s3d.extrude("Part", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), BODY_DEPTH)
opening = s3d.extrude("Through opening", s3d.rect(THROUGH_OPENING_WIDTH, THROUGH_OPENING_WIDTH), BODY_DEPTH + 2 * CUTTER_EXTRA)
s3d.at(opening, z=-CUTTER_EXTRA)
s3d.cut(body, opening)
counterbore = s3d.extrude("Counterbore", s3d.rect(COUNTERBORE_WIDTH, COUNTERBORE_WIDTH), COUNTERBORE_DEPTH + CUTTER_EXTRA)
s3d.at(counterbore, z=BODY_DEPTH - COUNTERBORE_DEPTH)
s3d.cut(body, counterbore)