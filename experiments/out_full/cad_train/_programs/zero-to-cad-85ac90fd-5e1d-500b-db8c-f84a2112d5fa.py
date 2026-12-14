import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_HEIGHT = 15
POCKET_LENGTH = 50
POCKET_WIDTH = 25
STEP1_DEPTH = 5
STEP2_DEPTH = 9
STEP2_INSET = 5
PILOT_HOLE_DIA = 4
CHAMFER_SIZE = 0.8
BOSS_DIA = 12
BOSS_HEIGHT = 8
RIB_HEIGHT = 4
RIB_THICKNESS = 2
RIB_SPACING = 12

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=STEP1_DEPTH, on=base.face("top"))
s3d.pocket(base, s3d.rect(POCKET_LENGTH - 2 * STEP2_INSET, POCKET_WIDTH - 2 * STEP2_INSET), depth=STEP2_DEPTH + CHAMFER_SIZE, on=base.face("top"))
s3d.hole(base, PILOT_HOLE_DIA, on=base.face("top"))
boss = s3d.at(s3d.cylinder("side boss", BOSS_DIA, BOSS_HEIGHT), x=BLOCK_LENGTH / 2, z=BLOCK_HEIGHT / 2, ry=90)
s3d.join(base, boss)
rib_count = int((BLOCK_WIDTH - RIB_THICKNESS) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, BLOCK_LENGTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING, 0), z=-RIB_HEIGHT)
s3d.join(base, ribs)
