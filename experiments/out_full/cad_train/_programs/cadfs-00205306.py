import sand3d as s3d

INNER_RADIUS_LOWER = 7.5
OUTER_RADIUS = 12.5
INNER_RADIUS_UPPER = 9.0
BASE_DEPTH = 100.0
EXTENSION_DEPTH = 25.0
FILLET_RADIUS = 5.0

TOTAL_HEIGHT = BASE_DEPTH + EXTENSION_DEPTH

tube = s3d.cylinder("ParametricTube", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
s3d.fillet(tube, FILLET_RADIUS, edges="top bottom")
s3d.hole(tube, 2 * INNER_RADIUS_UPPER, depth=EXTENSION_DEPTH, on=tube.face("top"))
s3d.hole(tube, 2 * INNER_RADIUS_LOWER, depth=BASE_DEPTH, on=tube.face("bottom"))