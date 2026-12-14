import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
CORNER_RADIUS = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = ARM_WIDTH * 0.6
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 12.0
RIB_WIDTH = 6.0
RIB_LENGTH = ARM_WIDTH - 2 * CORNER_RADIUS
RIB_DEPTH = 2.0
RIB_COUNT = 3
CHAMFER = 0.8

base = s3d.box("Base", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(base, SLOT_WIDTH, depth=ARM_THICKNESS + 2 * CHAMFER, on=(0, 0))
s3d.hole(base, SLOT_WIDTH, depth=ARM_THICKNESS + 2 * CHAMFER, on=[(0, -(SLOT_LENGTH-SLOT_WIDTH)/2), (0, (SLOT_LENGTH-SLOT_WIDTH)/2)])
# The obround slot is formed by its straight-sided middle and round ends.
slot_middle = s3d.extrude("Slot middle", s3d.rect(SLOT_WIDTH, SLOT_LENGTH-SLOT_WIDTH), ARM_THICKNESS + 2*CHAMFER, both=True)
s3d.cut(base, slot_middle)
s3d.hole(base, SLOT_WIDTH, depth=ARM_THICKNESS + 2*CHAMFER, on=[(0, -(SLOT_LENGTH-SLOT_WIDTH)/2), (0, (SLOT_LENGTH-SLOT_WIDTH)/2)])
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS*2, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=(0, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-ARM_LENGTH/2+MOUNT_HOLE_OFFSET, 0), (ARM_LENGTH/2-MOUNT_HOLE_OFFSET, 0)])
s3d.chamfer(base, CHAMFER, edges="side", angle=89.0)