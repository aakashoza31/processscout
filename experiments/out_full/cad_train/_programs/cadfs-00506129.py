import sand3d as s3d
OUTER_RADIUS = 60
INNER_RADIUS = 45.05
TUBE_LENGTH = 150
SLOT_WIDTH = 11.75 * 2
SLOT_HEIGHT = 3.9 * 2
SLOT_CUT_DEPTH = 157.8

tube = s3d.tube("Tube", OUTER_RADIUS * 2, INNER_RADIUS * 2, TUBE_LENGTH)
slot = s3d.box("Slot cutter", SLOT_CUT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT)
s3d.at(slot, z=(TUBE_LENGTH - SLOT_HEIGHT) / 2)
s3d.cut(tube, slot)