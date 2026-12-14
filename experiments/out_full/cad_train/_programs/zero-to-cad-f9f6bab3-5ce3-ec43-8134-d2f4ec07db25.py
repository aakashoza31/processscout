import sand3d as s3d
ARM_LENGTH = 70.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_FROM_END = 5.0
CHAMFER_SIZE = 3.0
BOSS_EXTRA = 2.0
BOSS_HEIGHT = 3.0
BOSS_WIDTH = ARM_WIDTH - BOSS_EXTRA

horizontal = s3d.box("horizontal", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
vertical = s3d.at(s3d.box("vertical", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS), z=0)
cross = s3d.join(horizontal, vertical)
s3d.chamfer(cross, CHAMFER_SIZE)
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(4, ARM_LENGTH / 2 - HOLE_OFFSET_FROM_END).turn(rz=45))
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, ARM_THICKNESS + CHAMFER_SIZE * 2)
s3d.cut(cross, s3d.at(slot, z=-(ARM_THICKNESS + CHAMFER_SIZE * 2 - ARM_THICKNESS) / 2))
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_WIDTH, BOSS_HEIGHT), z=0)
s3d.join(cross, boss)