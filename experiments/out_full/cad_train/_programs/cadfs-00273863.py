import sand3d as s3d

OUTER_RADIUS = 17.78
INNER_RADIUS = 10.16
THICKNESS = 3.175
EDGE_ROUND = min(0.5, THICKNESS / 4)

washer = s3d.extrude("Washer", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(washer, 2 * INNER_RADIUS)
s3d.fillet(washer, EDGE_ROUND, edges="all")