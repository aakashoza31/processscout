import sand3d as s3d

OVAL_WIDTH = 70.0
OVAL_HEIGHT = 50.0
SQUARE_SIZE = 40.0
LOFT_HEIGHT = 80.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = LOFT_HEIGHT * 0.6
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 20.0
RIB_COUNT = 4

body = s3d.loft("LoftedBody",
    s3d.at(s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), z=0),
    s3d.at(s3d.rect(SQUARE_SIZE, SQUARE_SIZE), z=LOFT_HEIGHT))
s3d.hole(body, HOLE_DIAMETER, depth=LOFT_HEIGHT, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(z=LOFT_HEIGHT))
s3d.chamfer(body, CHAMFER_SIZE, edges="end")
body = s3d.at(body, x=-0.0453)