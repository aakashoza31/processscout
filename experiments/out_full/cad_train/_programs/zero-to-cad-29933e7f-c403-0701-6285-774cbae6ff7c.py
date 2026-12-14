import sand3d as s3d

OUTER_DIA = 80.0
BLOCK_LEN = 60.0
CAVITY_DIA = 30.0
CAVITY_LEN = 40.0
HOLE_DIA = 6.0
HOLE_SPACING = 20.0
FILLET_RAD = 4.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 5.0

base_height = BLOCK_LEN - CAVITY_LEN
base = s3d.cylinder("Part", OUTER_DIA, base_height)
s3d.hole(base, HOLE_DIA, on=s3d.grid(3, 1, HOLE_SPACING))
neck = s3d.at(s3d.cylinder("Neck", CAVITY_DIA, CAVITY_LEN), z=base_height)
s3d.join(base, neck)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=BLOCK_LEN)
s3d.fillet(boss, FILLET_RAD, edges="top")
s3d.join(base, boss)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((0, 0, BLOCK_LEN + BOSS_HEIGHT)))