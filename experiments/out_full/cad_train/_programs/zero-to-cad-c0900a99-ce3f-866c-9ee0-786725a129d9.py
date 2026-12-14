import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
CAVITY_DIAMETER = 30.0
CAVITY_DEPTH = 10.0
TAP_DIAMETER = 5.0
TAP_DEPTH = 12.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 15.0
HOLES_PER_ROW = 3
HOLE_ROWS = 2
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_SPACING = 10.0
RIB_COUNT = 5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
s3d.hole(base, CAVITY_DIAMETER, depth=CAVITY_DEPTH, on=base.face("top"))
s3d.hole(base, TAP_DIAMETER, depth=TAP_DEPTH, on=s3d.grid(HOLES_PER_ROW, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=BLOCK_HEIGHT))
boss = s3d.at(s3d.cylinder("Bottom boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(base, boss)

def rib(x, y):
    return s3d.at(s3d.box("Rib", RIB_THICKNESS, BLOCK_HEIGHT / 2, RIB_HEIGHT), x=x, y=y, z=BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2)

ribs = [rib(x, y) for x in (-2 * RIB_SPACING, -RIB_SPACING, 0, RIB_SPACING, 2 * RIB_SPACING) for y in (-(BLOCK_WIDTH / 2 + BLOCK_HEIGHT / 4), BLOCK_WIDTH / 2 + BLOCK_HEIGHT / 4)]
s3d.join(base, ribs)