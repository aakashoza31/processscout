import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 12.0
CORNER_CHAMFER = 1.5
INNER_CUT_LENGTH = 60.0
INNER_CUT_WIDTH = 30.0
RIB_THICKNESS = 4.0
RIB_SPACING = 14.0
GAP_WIDTH = RIB_SPACING - RIB_THICKNESS
NUM_RIBS = int((BASE_LENGTH - 2 * CORNER_CHAMFER) // RIB_SPACING)
NUM_GAPS = max(NUM_RIBS - 1, 0)

frame = s3d.extrude("frame", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(INNER_CUT_LENGTH, INNER_CUT_WIDTH), BASE_HEIGHT)
s3d.cut(frame, opening)
s3d.chamfer(frame, CORNER_CHAMFER, angle=1.0)
first_gap = -BASE_LENGTH / 2 + CORNER_CHAMFER + RIB_THICKNESS + GAP_WIDTH / 2
slot_start = first_gap + (NUM_GAPS - 1) * RIB_SPACING / 2
slots = s3d.at(s3d.box("slot", GAP_WIDTH, BASE_WIDTH + 2 * CORNER_CHAMFER, BASE_HEIGHT), on=s3d.grid(NUM_GAPS, 1, RIB_SPACING).move(x=slot_start), z=-BASE_HEIGHT / 2)
s3d.cut(frame, slots)