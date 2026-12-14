import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 5.0
CORNER_RADIUS = 4.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = ARM_WIDTH - 2 * CORNER_RADIUS - 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 10.0
PATTERN_MARGIN = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("ArmPlate", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=CORNER_RADIUS), ARM_THICKNESS)
slot = s3d.poly([
    (-SLOT_LENGTH / 2 + CHAMFER_SIZE, -SLOT_WIDTH / 2),
    (SLOT_LENGTH / 2 - CHAMFER_SIZE, -SLOT_WIDTH / 2),
    (SLOT_LENGTH / 2, -SLOT_WIDTH / 2 + CHAMFER_SIZE),
    (SLOT_LENGTH / 2, SLOT_WIDTH / 2 - CHAMFER_SIZE),
    (SLOT_LENGTH / 2 - CHAMFER_SIZE, SLOT_WIDTH / 2),
    (-SLOT_LENGTH / 2 + CHAMFER_SIZE, SLOT_WIDTH / 2),
    (-SLOT_LENGTH / 2, SLOT_WIDTH / 2 - CHAMFER_SIZE),
    (-SLOT_LENGTH / 2, -SLOT_WIDTH / 2 + CHAMFER_SIZE),
])
s3d.cut(plate, s3d.extrude("SlotCutter", slot, ARM_THICKNESS))
num_x = int((ARM_LENGTH - 2 * PATTERN_MARGIN) // HOLE_SPACING_X)
num_y = int((ARM_WIDTH - 2 * PATTERN_MARGIN) // HOLE_SPACING_Y)
pattern_origin_x = -ARM_LENGTH / 2 + PATTERN_MARGIN
pattern_origin_y = -ARM_WIDTH / 2 + PATTERN_MARGIN
perforations = s3d.grid(num_x, num_y, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=pattern_origin_x + (num_x - 1) * HOLE_SPACING_X / 2, y=pattern_origin_y + (num_y - 1) * HOLE_SPACING_Y / 2)
s3d.hole(plate, HOLE_DIAMETER, on=perforations)
mounts = s3d.grid(2, 1, ARM_LENGTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts)