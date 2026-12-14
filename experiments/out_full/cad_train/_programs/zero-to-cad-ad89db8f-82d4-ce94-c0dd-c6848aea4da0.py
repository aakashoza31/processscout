import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
SLOT_CUT_WIDTH = 6.0
SLOT_TOP_LENGTH = 40.0
SLOT_VERTICAL_HEIGHT = 30.0
SLOT_BOTTOM_LENGTH = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=FILLET_RADIUS), PLATE_THICKNESS)
# The three overlapping rectangular cuts form one continuous stepped slot.
slot = s3d.extrude("Slot", s3d.rect(SLOT_TOP_LENGTH, SLOT_CUT_WIDTH), PLATE_THICKNESS + 2.0)
slot = s3d.at(slot, x=0, y=SLOT_VERTICAL_HEIGHT / 2.0 + SLOT_CUT_WIDTH / 2.0, z=-1.0)
vertical = s3d.extrude("VerticalSlot", s3d.rect(SLOT_CUT_WIDTH, SLOT_VERTICAL_HEIGHT), PLATE_THICKNESS + 2.0)
vertical = s3d.at(vertical, x=SLOT_TOP_LENGTH / 2.0 - SLOT_CUT_WIDTH / 2.0, z=-1.0)
bottom = s3d.extrude("BottomSlot", s3d.rect(SLOT_BOTTOM_LENGTH, SLOT_CUT_WIDTH), PLATE_THICKNESS + 2.0)
bottom = s3d.at(bottom, x=(SLOT_TOP_LENGTH - SLOT_BOTTOM_LENGTH) / 2.0, y=-SLOT_VERTICAL_HEIGHT / 2.0 - SLOT_CUT_WIDTH / 2.0, z=-1.0)
s3d.cut(plate, slot, vertical, bottom)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET_X))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=20.0)