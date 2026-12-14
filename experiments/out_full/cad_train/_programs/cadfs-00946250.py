import sand3d as s3d

OUTER_RADIUS = 7.5
OVERALL_HEIGHT = 6.0
FILLET_RADIUS = 1.0
POCKET_RADIUS = 4.5
POCKET_DEPTH = 2.5

body = s3d.cylinder("ParametricSolid", 2 * OUTER_RADIUS, OVERALL_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.hole(body, 2 * POCKET_RADIUS, depth=POCKET_DEPTH, on=(0, 0, OVERALL_HEIGHT))