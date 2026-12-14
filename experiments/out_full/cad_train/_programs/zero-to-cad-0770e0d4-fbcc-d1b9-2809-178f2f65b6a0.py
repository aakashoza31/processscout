import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 22.0
BELLOWS_HEIGHT = 60.0
CHAMFER_DIST = 1.0

bellows = s3d.tube("Bellows", OUTER_RADIUS * 2, INNER_RADIUS * 2, BELLOWS_HEIGHT)
s3d.chamfer(bellows, CHAMFER_DIST, edges="all")