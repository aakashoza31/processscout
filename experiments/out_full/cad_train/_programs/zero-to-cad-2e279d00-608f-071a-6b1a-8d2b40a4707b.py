import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_LEN = ARM_WIDTH - 2 * SLOT_WIDTH - 2.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_OFFSET_FROM_END = 15.0
CHAMFER_DISTANCE = 0.5

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
slot_center_offset = SLOT_OFFSET + SLOT_LENGTH / 2
slots = s3d.extrude("side slot cutter", s3d.rect(ARM_LENGTH + 4 * CHAMFER_DISTANCE, SLOT_LENGTH), SLOT_WIDTH)
slots = s3d.at(slots, y=-slot_center_offset, z=(ARM_THICKNESS - SLOT_WIDTH) / 2)
other_slot = s3d.at(s3d.copy(slots), y=slot_center_offset)
arm = s3d.cut(arm, slots, other_slot)

rib_count = int((ARM_LENGTH - 2 * RIB_SPACING) / RIB_SPACING) + 1
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LEN), RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(rib_count, 1, RIB_SPACING))
arm = s3d.join(arm, ribs)

hole_x = ARM_LENGTH / 2 - HOLE_OFFSET_FROM_END
s3d.hole(arm, HOLE_DIAMETER, on=(hole_x, 0), depth=HOLE_DEPTH)
s3d.chamfer(arm, CHAMFER_DISTANCE, angle=30)