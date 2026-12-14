import sand3d as s3d

HALF_WIDTH = 381.0
HALF_HEIGHT = 508.0
BODY_DEPTH = 560.71
HOLE_RADIUS = 279.4
RIM_CHAMFER = 25.4
FRONT_CUT_DEPTH = 50.8
BACK_CUT_DEPTH = 63.5

body = s3d.box("ParametricBody", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, BODY_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, depth=FRONT_CUT_DEPTH, cbore=(2 * (HOLE_RADIUS + RIM_CHAMFER), RIM_CHAMFER), on=body.face("top"))
s3d.hole(body, 2 * HOLE_RADIUS, depth=BACK_CUT_DEPTH, cbore=(2 * (HOLE_RADIUS + RIM_CHAMFER), RIM_CHAMFER), on=body.face("bottom"))