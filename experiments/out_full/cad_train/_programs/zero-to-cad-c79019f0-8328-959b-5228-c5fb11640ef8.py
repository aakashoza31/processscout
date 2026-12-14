import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 15.0
CORNER_FILLET = 4.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 20.0
BOSS_BOTTOM_DIA = 30.0
BOSS_MID_DIA = 20.0
BOSS_TOP_DIA = 10.0
BOSS_BOTTOM_H = 8.0
BOSS_MID_H = 6.0
BOSS_TOP_H = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_SPACING = 20.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 4.0

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=CORNER_FILLET), BLOCK_HEIGHT)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET, 0))
lower_boss = s3d.at(s3d.cylinder("LowerBoss", BOSS_BOTTOM_DIA, BOSS_BOTTOM_H), z=BLOCK_HEIGHT)
s3d.join(base, lower_boss)
middle_boss = s3d.at(s3d.cylinder("MiddleBoss", BOSS_MID_DIA, BOSS_MID_H), z=BLOCK_HEIGHT + BOSS_BOTTOM_H)
s3d.join(base, middle_boss)
upper_boss = s3d.at(s3d.cylinder("UpperBoss", BOSS_TOP_DIA, BOSS_TOP_H), z=BLOCK_HEIGHT + BOSS_BOTTOM_H + BOSS_MID_H)
s3d.join(base, upper_boss)
underside_rib = s3d.at(s3d.box("UndersideRib", BLOCK_LENGTH - 2 * RIB_SPACING, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, underside_rib)
top_rib = s3d.at(s3d.box("TopRib", RIB_WIDTH, BLOCK_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), z=BLOCK_HEIGHT + BOSS_BOTTOM_H + BOSS_MID_H + BOSS_TOP_H)
s3d.join(base, top_rib)
slot = s3d.at(s3d.box("SlotCutter", SLOT_LENGTH, SLOT_DEPTH + 2 * CHAMFER_DIST, SLOT_WIDTH), y=BLOCK_WIDTH / 2 - SLOT_DEPTH / 2 + CHAMFER_DIST, z=BLOCK_HEIGHT / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, angle=30)