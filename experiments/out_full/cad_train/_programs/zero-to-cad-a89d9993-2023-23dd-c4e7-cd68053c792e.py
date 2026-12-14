import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 25.0
LEVER_THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_OFFSET = 15.0
BOSS_HEIGHT = 15.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 0.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0

base = s3d.box("lever", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS)
boss_x = LEVER_LENGTH / 2 - BOSS_OFFSET
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=boss_x)
s3d.fillet(boss, FILLET_RADIUS, edges="top bottom")
s3d.join(base, boss)
slot_x = LEVER_LENGTH / 2 - SLOT_LENGTH / 2 - 5
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, LEVER_THICKNESS + 1), x=slot_x, z=-0.5)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=(0, 0))
s3d.pocket(base, s3d.rect(RIB_WIDTH, RIB_WIDTH), depth=RIB_HEIGHT, on=s3d.Frame((boss_x, 0, BOSS_HEIGHT)))
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_SPACING / 2, 0), (MOUNT_HOLE_SPACING / 2, 0)])