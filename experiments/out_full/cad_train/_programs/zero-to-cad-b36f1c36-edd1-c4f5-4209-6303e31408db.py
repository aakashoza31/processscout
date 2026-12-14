import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
STEP_HEIGHT = 3.0
STEP_WIDTH = 12.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_SPACING = 15.0
NUM_SLOTS = 3
PIN_HOLE_DIA = 8.0
MOUNT_HOLE_DIA = 6.0
CHAMFER_SIZE = 0.2

arm = s3d.extrude("Arm", s3d.poly([
    (-ARM_WIDTH / 2, -ARM_THICKNESS / 2),
    (ARM_WIDTH / 2, -ARM_THICKNESS / 2),
    (ARM_WIDTH / 2, ARM_THICKNESS / 2 - STEP_HEIGHT),
    (STEP_WIDTH / 2, ARM_THICKNESS / 2 - STEP_HEIGHT),
    (STEP_WIDTH / 2, ARM_THICKNESS / 2),
    (-STEP_WIDTH / 2, ARM_THICKNESS / 2),
    (-STEP_WIDTH / 2, ARM_THICKNESS / 2 - STEP_HEIGHT),
    (-ARM_WIDTH / 2, ARM_THICKNESS / 2 - STEP_HEIGHT),
]), ARM_LENGTH)
s3d.hole(arm, PIN_HOLE_DIA)

def slot_cutter(z):
    return s3d.at(s3d.box("slot cutter", ARM_WIDTH + 0.01, SLOT_WIDTH, SLOT_LENGTH), x=ARM_WIDTH / 2 - (ARM_WIDTH + 0.01) / 2, z=z - SLOT_LENGTH / 2)

start_slot = (ARM_LENGTH - (NUM_SLOTS - 1) * SLOT_SPACING) / 2
s3d.cut(arm, slot_cutter(start_slot), slot_cutter(start_slot + SLOT_SPACING), slot_cutter(start_slot + 2 * SLOT_SPACING))
s3d.chamfer(arm, CHAMFER_SIZE)