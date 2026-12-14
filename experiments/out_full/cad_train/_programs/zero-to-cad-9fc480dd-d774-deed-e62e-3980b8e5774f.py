import sand3d as s3d

BODY_WIDTH = 80.0
BODY_DEPTH = 45.0
BODY_HEIGHT = 12.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("combined_body", s3d.rect(BODY_WIDTH + 2 * RIB_WIDTH, BODY_DEPTH), BODY_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=45)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))