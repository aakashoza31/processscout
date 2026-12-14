import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
TOP_FILLET_RADIUS = 5.0
BOTTOM_CHAMFER = 2.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_DEPTH = 6.0
RIB_SPACING = 20.0

body = s3d.extrude("Parametric block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.chamfer(body, BOTTOM_CHAMFER, edges="bottom")
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs = s3d.extrude("rib cutter", s3d.rect(RIB_WIDTH, BLOCK_WIDTH - 2 * WALL_THICKNESS), RIB_DEPTH + 1)
ribs = s3d.at(ribs, z=BLOCK_HEIGHT - RIB_DEPTH - 1)
ribs = s3d.at(ribs, on=s3d.grid(3, 1, RIB_SPACING))
s3d.cut(body, ribs)
boss = s3d.cylinder("side boss", BOSS_DIAMETER, BOSS_HEIGHT + 1)
boss = s3d.at(boss, x=BLOCK_LENGTH / 2 - 1, y=0, z=BLOCK_HEIGHT / 2, ry=90)
s3d.join(body, boss)