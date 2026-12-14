import sand3d as s3d

HALF_WIDTH = 42.799
HALF_HEIGHT = 26.9875
CORNER_RADIUS = 5.08
THICKNESS = 6.35
SLOT_HALF_WIDTH = 36.449
SLOT_BOTTOM = -16.1
SLOT_TOP = -3.29
LETTER_HEIGHT = 13.0
LETTER_DEPTH = THICKNESS + 2.0
LETTER_SPACING = 19.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), THICKNESS)
slot = s3d.rect(2 * SLOT_HALF_WIDTH, SLOT_TOP - SLOT_BOTTOM)
plate = s3d.cut(plate, s3d.at(s3d.extrude("Slot cutter", slot, LETTER_DEPTH), y=(SLOT_TOP + SLOT_BOTTOM) / 2, z=(THICKNESS - LETTER_DEPTH) / 2))
letters = s3d.text("A", LETTER_HEIGHT)
forbidden = None
