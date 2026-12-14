import sand3d as s3d

OUTER_WIDTH = 406.4
EXTRUSION_OFFSET = 25.4
OUTER_SIZE = OUTER_WIDTH + EXTRUSION_OFFSET
OPENING_SIZE = 330.2
CUT_LENGTH = 1270.0

frame = s3d.box("Frame", OUTER_SIZE, OUTER_SIZE, OUTER_SIZE)
cutter_x = s3d.at(s3d.box("Opening cutter X", CUT_LENGTH, OPENING_SIZE, OPENING_SIZE), z=(OUTER_SIZE - OPENING_SIZE) / 2)
cutter_y = s3d.at(s3d.box("Opening cutter Y", OPENING_SIZE, CUT_LENGTH, OPENING_SIZE), z=(OUTER_SIZE - OPENING_SIZE) / 2)
cutter_z = s3d.at(s3d.box("Opening cutter Z", OPENING_SIZE, OPENING_SIZE, CUT_LENGTH), z=(OUTER_SIZE - CUT_LENGTH) / 2)
s3d.cut(frame, cutter_x, cutter_y, cutter_z)