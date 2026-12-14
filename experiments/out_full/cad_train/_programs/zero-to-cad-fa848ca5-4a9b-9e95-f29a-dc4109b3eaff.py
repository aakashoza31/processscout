import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 15.0
HOLE_ROWS = 3
HOLE_COLS = 4
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0

body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.pocket(body, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=CAP_HEIGHT - WALL_THICKNESS, on=body.face("top"))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.hole(body, HOLE_DIAMETER, depth=CAP_HEIGHT, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
boss = s3d.cylinder("Bottom boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.at(boss, z=-BOSS_HEIGHT)
s3d.join(body, boss)
