import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 10
BOSS_DIAMETER = 20
BOSS_HEIGHT = 12
SLOT_WIDTH = 5
SLOT_LENGTH = 15
SLOT_SPACING = 20
NUM_SLOTS = 3
CHAMFER_SIZE = 1

arm = s3d.box("base", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.join(arm, boss)
slot_tool = s3d.box("slot cutter", SLOT_LENGTH, ARM_WIDTH + 2 * CHAMFER_SIZE, SLOT_WIDTH)
slot_tool = s3d.at(slot_tool, z=(ARM_THICKNESS - SLOT_WIDTH) / 2)
s3d.cut(arm, s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))
s3d.chamfer(arm, CHAMFER_SIZE, angle=1)
