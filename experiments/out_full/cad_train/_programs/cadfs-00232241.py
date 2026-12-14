import sand3d as s3d

INNER_HALF_WIDTH = 323.97
INNER_HALF_DEPTH = 212.15
OUTER_HALF_WIDTH = 330
OUTER_HALF_DEPTH = 220
OVERALL_DEPTH = 440
LIP_DEPTH = 20

lip = s3d.extrude("mesh", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH), LIP_DEPTH)
body = s3d.at(s3d.extrude("body", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH), OVERALL_DEPTH - LIP_DEPTH), z=LIP_DEPTH)
s3d.join(lip, body)
s3d.transform(lip, rx=180)
s3d.at(lip, z=OVERALL_DEPTH)