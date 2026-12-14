import sand3d as s3d
OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 5
CHAMFER_DISTANCE = 1
LOGO_DIAMETER = 40
LOGO_DEPTH = 2
HOLE_DIAMETER = 3
HOLE_PATTERN_RADIUS = 30
HOLE_COUNT = 12
body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom", angle=45)
s3d.shell(body, WALL_THICKNESS, open=None)
s3d.pocket(body, s3d.circle(LOGO_DIAMETER), depth=LOGO_DEPTH, on=body.face("top"))
s3d.hole(body, HOLE_DIAMETER, depth=CAP_HEIGHT + 2 * WALL_THICKNESS, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))