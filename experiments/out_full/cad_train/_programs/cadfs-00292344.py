import sand3d as s3d
OVERALL_WIDTH = 2 * 39.22
OVERALL_LENGTH = 2 * 79.36
BODY_DEPTH = 7.3
CORNER_RADIUS = 39.22 - 25.09
EDGE_ROUND = 7.1 / 2
body = s3d.extrude("rounded_body", s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH, r=CORNER_RADIUS), BODY_DEPTH)
body = s3d.at(body, z=0)
body = s3d.chamfer(body, EDGE_ROUND, edges="top bottom", angle=30)
