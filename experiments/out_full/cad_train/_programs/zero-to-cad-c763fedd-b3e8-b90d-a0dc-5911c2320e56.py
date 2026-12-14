import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 8.0
CHAMFER_SIZE = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = ARM_WIDTH - 6.0
SLOT_SPACING = 15.0
NUM_SLOTS = 3
EDGE_CLEARANCE = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 12.0
TOTAL_THICKNESS = ARM_THICKNESS + RIB_HEIGHT
LOWER_RIB_HEIGHT = RIB_HEIGHT - CHAMFER_SIZE
base = s3d.box("ParametricArm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
lower_rib = s3d.at(s3d.box("RibBase", RIB_WIDTH, ARM_WIDTH, LOWER_RIB_HEIGHT), z=ARM_THICKNESS)
tapered_rib = s3d.at(s3d.extrude("RibTop", s3d.rect(RIB_WIDTH, ARM_WIDTH), CHAMFER_SIZE, taper=45), z=ARM_THICKNESS + LOWER_RIB_HEIGHT)
s3d.join(base, lower_rib, tapered_rib)
slot_start = -ARM_LENGTH / 2 + EDGE_CLEARANCE + SLOT_SPACING / 2
slot_frames = [s3d.Frame((slot_start, 0, 0)), s3d.Frame((slot_start + SLOT_SPACING, 0, 0)), s3d.Frame((slot_start + 2 * SLOT_SPACING, 0, 0))]
slot_tool = s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), TOTAL_THICKNESS + 0.1)
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
hole_frames = [s3d.Frame((-ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET, -ARM_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0)), s3d.Frame((ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, -ARM_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0)), s3d.Frame((-ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET, ARM_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0)), s3d.Frame((ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, ARM_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0))]
s3d.hole(base, MOUNT_HOLE_DIA, on=hole_frames)