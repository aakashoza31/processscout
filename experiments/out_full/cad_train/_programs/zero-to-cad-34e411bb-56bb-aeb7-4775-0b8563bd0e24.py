import sand3d as s3d

BODY_OUTER_DIAMETER = 80.0
BODY_HEIGHT = 50.0
BODY_LENGTH = 60.0
WALL_THICKNESS = 4.0
VENT_DIAMETER = 4.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 12.0
VENT_ROWS = 3
VENT_COLUMNS = 4

body = s3d.box("body", BODY_OUTER_DIAMETER, BODY_HEIGHT, BODY_LENGTH)
cavity = s3d.at(s3d.box("cavity", BODY_OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_HEIGHT - 2 * WALL_THICKNESS, BODY_LENGTH + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
# The vent grid lies on the -X side, with its columns along Y and rows along Z.
vents = s3d.at(s3d.cylinder("vent", VENT_DIAMETER, BODY_OUTER_DIAMETER + WALL_THICKNESS), ry=90, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(y=-18, z=BODY_LENGTH / 2 - 12))
s3d.cut(body, vents)