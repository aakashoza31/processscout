import sand3d as s3d
WIDTH = 60.0
DEPTH = 40.0
BASE_THICKNESS = 6.0
WALL_HEIGHT = 20.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
TOP_FILLET_RADIUS = 3.0
EDGE_CHAMFER = 1.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH), BASE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom")
block = s3d.at(s3d.extrude("raised block", s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), WALL_HEIGHT), z=BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS + WALL_HEIGHT)
s3d.fillet(boss, TOP_FILLET_RADIUS, edges="top")
s3d.join(base, block, boss)