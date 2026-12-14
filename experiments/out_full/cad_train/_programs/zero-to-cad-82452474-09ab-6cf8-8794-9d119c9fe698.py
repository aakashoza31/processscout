import sand3d as s3d

PLATE_THICKNESS = 5.0
ARM_WIDTH = 20.0
ARM_LENGTH = 40.0
CAVITY_RADIUS = 15.0
CAVITY_DEPTH = 3.0
CHAMFER_DIST = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 15.0
SLOTS_PER_ARM = 5
CENTER_CLEARANCE = 2.0
END_MARGIN = 5.0
RIB_DEPTH = 2.0
RIB_WIDTH = ARM_WIDTH - 4.0
MOUNT_HOLE_RADIUS = 4.0
MOUNT_HOLE_DEPTH = PLATE_THICKNESS

HALF_ARM_W = ARM_WIDTH / 2.0
HALF_TOTAL_LEN = ARM_LENGTH + HALF_ARM_W
USABLE_START = CAVITY_RADIUS + SLOT_LENGTH / 2.0 + CENTER_CLEARANCE
USABLE_END = ARM_LENGTH - END_MARGIN - SLOT_LENGTH / 2.0
SLOT_SPACING = (USABLE_END - USABLE_START) / (SLOTS_PER_ARM - 1)
RIB_LENGTH = ARM_LENGTH - CAVITY_RADIUS - 5.0

plate = s3d.extrude("CrossPlate", s3d.poly([
    (-HALF_ARM_W, HALF_TOTAL_LEN), (HALF_ARM_W, HALF_TOTAL_LEN),
    (HALF_ARM_W, HALF_ARM_W), (HALF_TOTAL_LEN, HALF_ARM_W),
    (HALF_TOTAL_LEN, -HALF_ARM_W), (HALF_ARM_W, -HALF_ARM_W),
    (HALF_ARM_W, -HALF_TOTAL_LEN), (-HALF_ARM_W, -HALF_TOTAL_LEN),
    (-HALF_ARM_W, -HALF_ARM_W), (-HALF_TOTAL_LEN, -HALF_ARM_W),
    (-HALF_TOTAL_LEN, HALF_ARM_W), (-HALF_ARM_W, HALF_ARM_W),
], chamfer=CHAMFER_DIST), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(CAVITY_RADIUS * 2.0), depth=CAVITY_DEPTH, on=plate.face("top"))

slot_centres = (USABLE_START + USABLE_END) / 2.0
right_slots = s3d.grid(SLOTS_PER_ARM, 1, SLOT_SPACING).move(x=slot_centres)
left_slots = s3d.grid(SLOTS_PER_ARM, 1, SLOT_SPACING).move(x=-slot_centres)
slot_tool = s3d.extrude("SlotTool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.copy(slot_tool), on=right_slots), s3d.at(slot_tool, on=left_slots))

s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_DEPTH,
           on=plate.face("top").move(x=CAVITY_RADIUS + RIB_LENGTH / 2.0))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_DEPTH,
           on=plate.face("top").move(x=-(CAVITY_RADIUS + RIB_LENGTH / 2.0)))