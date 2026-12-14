import sand3d as s3d

OUTER_RADIUS = 9.525
INNER_RADIUS = 5.75
OVERALL_LENGTH = 190.5
COUNTERBORE_DEPTH = 38.1

body = s3d.extrude("machined_body", s3d.circle(OUTER_RADIUS * 2), OVERALL_LENGTH)
s3d.hole(body, INNER_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, OVERALL_LENGTH)))
s3d.hole(body, INNER_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))