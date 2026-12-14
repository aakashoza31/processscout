import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 15.0
BEARING_DIA = 30.0
BEARING_DEPTH = 7.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 20.0
SLOT_DEPTH = 5.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 10.0
COUNTERBORE_DIA = 20.0
COUNTERBORE_DEPTH = 4.0
BOSS_HOLE_DIA = 6.0
HOLE_PATTERN_SPACING_X = 60.0
HOLE_PATTERN_SPACING_Y = 30.0
MOUNT_HOLE_DIA = 5.0
FILLET_RADIUS = 2.0

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_HEIGHT)
base = s3d.cut(base, s3d.cylinder("Bearing cutter", BEARING_DIA, BEARING_DEPTH))
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
base = s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * SLOT_OFFSET)))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=BLOCK_HEIGHT)
base = s3d.join(base, boss)
counterbore = s3d.at(s3d.cylinder("Counterbore cutter", COUNTERBORE_DIA, COUNTERBORE_DEPTH), z=BLOCK_HEIGHT + BOSS_HEIGHT - COUNTERBORE_DEPTH)
base = s3d.cut(base, counterbore)
base = s3d.hole(base, BOSS_HOLE_DIA, on=(0, 0))
base = s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, HOLE_PATTERN_SPACING_X, HOLE_PATTERN_SPACING_Y))