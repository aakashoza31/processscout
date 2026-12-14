import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_INTERPENETRATION = 2.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 15.0
CHAMFER_SIZE = 1.0

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.extrude("rib", s3d.rect(BLOCK_LENGTH + 2 * RIB_THICKNESS, BLOCK_WIDTH + 2 * RIB_THICKNESS), RIB_HEIGHT, on=base.face("top").offset(-RIB_INTERPENETRATION))
rib_inner = s3d.extrude("rib_inner", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), RIB_HEIGHT, on=base.face("top").offset(-RIB_INTERPENETRATION))
s3d.cut(rib, rib_inner)
s3d.join(base, rib)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT + RIB_INTERPENETRATION)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top", angle=45)
boss = s3d.at(boss, z=BLOCK_HEIGHT - RIB_INTERPENETRATION)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))