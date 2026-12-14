import sand3d as s3d

FLANGE_WIDTH = 60.0
FLANGE_LENGTH = 80.0
FLANGE_THICK = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 8.0
SHAFT_RADIUS = 5.0
SHAFT_LENGTH = 30.0
CHAMFER_DIST = 0.5
SLOT_WIDTH = 20.0
SLOT_LENGTH = 5.0
SLOT_DEPTH = 2.0

base = s3d.box("Flange", FLANGE_WIDTH, FLANGE_LENGTH, FLANGE_THICK)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=FLANGE_THICK)
s3d.join(base, boss)
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), z=FLANGE_THICK + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, angle=1)

shaft = s3d.cone("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
shaft = s3d.at(shaft, rx=-90, z=FLANGE_THICK)
s3d.join(base, shaft)