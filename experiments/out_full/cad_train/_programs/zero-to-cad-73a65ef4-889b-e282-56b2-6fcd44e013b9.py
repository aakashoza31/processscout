import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
PIVOT_RADIUS = 4.0
PIVOT_HOLE_DIA = 6.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 6.0
POCKET_OFFSET = 30.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0
KEY_WIDTH = 6.0
KEY_DEPTH = 3.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 40.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
pivot_x = -ARM_LENGTH / 2 + 8.0
pivot = s3d.at(s3d.cylinder("Pivot boss", PIVOT_RADIUS * 2, ARM_THICKNESS), x=pivot_x)
s3d.join(arm, pivot)
s3d.hole(arm, PIVOT_HOLE_DIA, on=[(pivot_x, 0)])
s3d.hole(arm, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))
pocket_x = -ARM_LENGTH / 2 + POCKET_OFFSET
pocket = s3d.at(s3d.box("Side pocket tool", POCKET_DEPTH, ARM_THICKNESS + 2, POCKET_WIDTH), x=pocket_x, y=-ARM_WIDTH / 2 + (ARM_THICKNESS + 2) / 2 - 1, z=ARM_THICKNESS / 2 - POCKET_WIDTH / 2)
s3d.cut(arm, pocket)
slot_x = ARM_LENGTH / 4
slot = s3d.at(s3d.box("Slot tool", SLOT_WIDTH, ARM_THICKNESS + 2, SLOT_DEPTH), x=slot_x, y=ARM_WIDTH / 2 - (ARM_THICKNESS + 2) / 2 + 1, z=ARM_THICKNESS / 2 - SLOT_DEPTH / 2)
key = s3d.at(s3d.box("Key tool", KEY_WIDTH, ARM_THICKNESS + 2, KEY_DEPTH), x=slot_x, y=ARM_WIDTH / 2 - (ARM_THICKNESS + 2) / 2 + 1, z=ARM_THICKNESS / 2 - SLOT_DEPTH / 2 - KEY_DEPTH / 2)
s3d.cut(arm, slot, key)
s3d.chamfer(arm, CHAMFER_SIZE, edges="top")