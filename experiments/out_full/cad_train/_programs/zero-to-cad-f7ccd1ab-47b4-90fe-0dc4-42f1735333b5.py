import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
FRAME_THICKNESS = 10
BOSS_DIAMETER = 30
BOSS_HEIGHT = 8
CHAMFER = 1
SLOT_LENGTH = 12
SLOT_WIDTH = 4
SLOT_DEPTH = FRAME_THICKNESS
SLOT_OFFSET_FROM_CENTER = ARM_LENGTH / 2 - SLOT_LENGTH / 2 - 5
HOLE_DIA = 5.5
HOLE_SPACING = 20

vertical = s3d.extrude("cross plate", s3d.rect(ARM_WIDTH, ARM_LENGTH), FRAME_THICKNESS)
horizontal = s3d.extrude("cross arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), FRAME_THICKNESS)
s3d.join(vertical, horizontal)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(vertical, boss)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + 2)
slots = s3d.at(slot_tool, on=s3d.ring(4, SLOT_OFFSET_FROM_CENTER))
s3d.cut(vertical, slots)
s3d.hole(vertical, HOLE_DIA, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(vertical, CHAMFER)
