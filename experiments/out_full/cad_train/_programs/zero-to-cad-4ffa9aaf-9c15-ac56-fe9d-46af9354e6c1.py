import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_COUNT = 5
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET_X, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET_Y))
slot_radius = BOSS_DIAMETER / 2 + SLOT_WIDTH / 2 + SLOT_LENGTH / 2
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_HEIGHT + BOSS_HEIGHT + 2 * CHAMFER_SIZE)
slot_tool = s3d.at(slot_tool, z=-CHAMFER_SIZE)
s3d.cut(base, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_radius)))