import sand3d as s3d

WIDTH = 60.0
HEIGHT = 80.0
THICKNESS = 5.0
Z_LEG_HEIGHT = 20.0
Z_LEG_OFFSET = 30.0
Z_MIDDLE_HEIGHT = 30.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 5.0
BASE_RECESS_DEPTH = 3.0
BASE_RECESS_MARGIN = 8.0
CHAMFER = 0.8

body = s3d.extrude("Z profile", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2 + Z_LEG_HEIGHT),
    (-WIDTH / 2 + Z_LEG_OFFSET, -HEIGHT / 2 + Z_LEG_HEIGHT),
    (-WIDTH / 2 + Z_LEG_OFFSET, -HEIGHT / 2 + Z_LEG_HEIGHT + Z_MIDDLE_HEIGHT),
    (WIDTH / 2, -HEIGHT / 2 + Z_LEG_HEIGHT + Z_MIDDLE_HEIGHT),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, HEIGHT / 2),
]), THICKNESS)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, THICKNESS + 2), depth=THICKNESS)
s3d.chamfer(body, CHAMFER, edges="side")