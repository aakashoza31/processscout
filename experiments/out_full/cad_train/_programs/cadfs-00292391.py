import sand3d as s3d

OUTER_WIDTH = 76.2
BAR_THICKNESS = 6.35
OPENING_WIDTH = OUTER_WIDTH - 2 * BAR_THICKNESS
CUT_EXTENSION = 1.0
CUTTER_LENGTH = OUTER_WIDTH + 2 * CUT_EXTENSION

frame = s3d.box("Open cube frame", OUTER_WIDTH, OUTER_WIDTH, OUTER_WIDTH)
x_tunnel = s3d.at(s3d.box("X tunnel", CUTTER_LENGTH, OPENING_WIDTH, OPENING_WIDTH), z=(OUTER_WIDTH - OPENING_WIDTH) / 2)
s3d.cut(frame, x_tunnel)
y_tunnel = s3d.at(s3d.box("Y tunnel", OPENING_WIDTH, CUTTER_LENGTH, OPENING_WIDTH), z=(OUTER_WIDTH - OPENING_WIDTH) / 2)
s3d.cut(frame, y_tunnel)
z_tunnel = s3d.at(s3d.box("Z tunnel", OPENING_WIDTH, OPENING_WIDTH, CUTTER_LENGTH), z=(OUTER_WIDTH - CUTTER_LENGTH) / 2)
s3d.cut(frame, z_tunnel)