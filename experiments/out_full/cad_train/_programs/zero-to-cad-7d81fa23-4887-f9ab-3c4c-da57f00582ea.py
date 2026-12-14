import sand3d as s3d
OUTER_DIA = 60
LENGTH = 30
WALL_THK = 2
SLOT_WIDTH = 10
SLOT_LENGTH = 20
SLOT_CHAMFER = 0.5
HOLE_DIA = 8

shell = s3d.tube("shell", OUTER_DIA, OUTER_DIA - 2 * WALL_THK, LENGTH)
slot = s3d.box("slot", WALL_THK * 2, SLOT_WIDTH, SLOT_LENGTH)
s3d.chamfer(slot, SLOT_CHAMFER)
slot = s3d.at(slot, x=OUTER_DIA / 2 - WALL_THK / 2, z=LENGTH / 2)
s3d.cut(shell, slot)
