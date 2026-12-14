import sand3d as s3d

TOP_X = 55.0
OUTER_X = 85.0
TOP_Y = 0.0
CORNER_Y = -40.0
BOTTOM_Y = -175.0
PLATE_THICKNESS = 3.0
PLATE_OFFSET = 25.4
HOLE_DIAMETER = 3.0
SLOT_WIDTH = 5.0
SLOT_START_Y = -17.5
SLOT_END_Y = -62.5
SLOT_CENTER_X = 52.8
Y_CENTRE = 87.5

plate = s3d.extrude("plate", s3d.poly([(-TOP_X, TOP_Y + Y_CENTRE), (TOP_X, TOP_Y + Y_CENTRE), (OUTER_X, CORNER_Y + Y_CENTRE), (0.0, BOTTOM_Y + Y_CENTRE), (-OUTER_X, CORNER_Y + Y_CENTRE)]), PLATE_THICKNESS)
# Symmetric paired circular through-holes, at the source's four levels.
HOLE_POINTS = [(7.5, -42.5), (-7.5, -42.5), (31.79, 57.5), (-31.79, 57.5), (31.79, 33.5), (-31.79, 33.5), (31.79, 82.5), (-31.79, 82.5)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POINTS)
slot = s3d.extrude("slot_tool", s3d.slot(abs(SLOT_START_Y - SLOT_END_Y) + SLOT_WIDTH, SLOT_WIDTH), PLATE_THICKNESS + 4.0)
slot = s3d.at(slot, x=SLOT_CENTER_X, y=(SLOT_START_Y + SLOT_END_Y) / 2.0 + Y_CENTRE, z=-2.0, rz=90)
slot_mirror = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(plate, slot, slot_mirror)