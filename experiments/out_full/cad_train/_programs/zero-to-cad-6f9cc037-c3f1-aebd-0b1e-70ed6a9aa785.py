import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
THICKNESS = 5.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 20.0
TAB_LENGTH = 10.0
TAB_WIDTH = 10.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET_X = 5.0
MOUNT_HOLE_SPACING_Y = 20.0

plate = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="top")
slot_x = -ARM_LENGTH / 2 + SLOT_OFFSET
slot = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 2 * CHAMFER_DIST)
s3d.cut(plate, s3d.at(slot, x=slot_x, z=-CHAMFER_DIST))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 3, ARM_LENGTH - 2 * MOUNT_HOLE_OFFSET_X, MOUNT_HOLE_SPACING_Y / 2))