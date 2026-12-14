import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
SLOT_NECK_WIDTH = 4.0
SLOT_WIDTH = 8.0
SLOT_HEAD_HEIGHT = 2.0
SLOT_DEPTH = PLATE_THICKNESS * 0.6
SLOT_SPACING = 15.0
NUM_SLOTS = 5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 1.0
RIB_SPACING = 20.0
EDGE_CHAMFER = 0.3

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
# Blind rectangular slot necks and widened shallow heads, located from the top.
neck = s3d.extrude("slot neck", s3d.rect(SLOT_NECK_WIDTH, PLATE_THICKNESS), SLOT_DEPTH)
head = s3d.extrude("slot head", s3d.rect(SLOT_WIDTH, SLOT_HEAD_HEIGHT), SLOT_HEAD_HEIGHT)
slot_x = [-PLATE_LENGTH / 2 + SLOT_SPACING, -PLATE_LENGTH / 2 + 2 * SLOT_SPACING, -PLATE_LENGTH / 2 + 3 * SLOT_SPACING, -PLATE_LENGTH / 2 + 4 * SLOT_SPACING, -PLATE_LENGTH / 2 + 5 * SLOT_SPACING]
s3d.cut(plate, s3d.at(neck, on=[s3d.Frame((x, 0, PLATE_THICKNESS - SLOT_DEPTH)) for x in slot_x]), s3d.at(head, on=[s3d.Frame((x, 0, PLATE_THICKNESS - SLOT_HEAD_HEIGHT)) for x in slot_x]))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET_X, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET_Y))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH), RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(z=PLATE_THICKNESS / 2))
s3d.join(plate, ribs)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")