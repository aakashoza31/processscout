import sand3d as s3d

BODY_LENGTH = 80.0
BODY_WIDTH = 50.0
BODY_HEIGHT = 20.0
INLET_DIA = 15.0
CAVITY_LENGTH = 30.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 12.0
CAVITY_START = 10.0
WEB_THICKNESS = 3.0
BOLT_HOLE_DIA = 5.0
BOLT_SPACING = 30.0
BOLT_OFFSET = -5.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("ValveBody", s3d.rect(BODY_WIDTH, BODY_HEIGHT), BODY_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")
cavity = s3d.extrude("CavityCutter", s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), CAVITY_LENGTH + BODY_LENGTH / 10)
s3d.cut(body, cavity)
web = s3d.at(s3d.extrude("Web", s3d.rect(CAVITY_WIDTH, WEB_THICKNESS), CAVITY_LENGTH), y=-WEB_THICKNESS / 2, z=CAVITY_START)
s3d.join(body, web)
s3d.hole(body, BOLT_HOLE_DIA, depth=BODY_LENGTH + 2 * (BODY_LENGTH / 10), csk=(BOLT_HOLE_DIA + 2 * CHAMFER_SIZE, 90), on=s3d.grid(2, 1, BOLT_SPACING).move(y=BOLT_OFFSET))
