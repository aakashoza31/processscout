import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
TS_SLOT_WIDTH = 12.0
TS_SLOT_DEPTH = 8.0
CLEARANCE_HOLE_DIA = 7.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 4.5
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 20.0

pivot_x = -ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET
clearance_x = pivot_x + TS_SLOT_WIDTH / 2 + 10
plate = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.pocket(plate, s3d.rect(TS_SLOT_WIDTH, TS_SLOT_DEPTH), depth=ARM_THICKNESS, on=s3d.Frame((pivot_x, 0, ARM_THICKNESS)))
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=(clearance_x, 0))
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(pivot_x, ARM_WIDTH / 2 - MOUNT_HOLE_OFFSET), (pivot_x, -ARM_WIDTH / 2 + MOUNT_HOLE_OFFSET)])
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")