import sand3d as s3d

FRONT_WIDTH = 80.0
FRONT_HEIGHT = 60.0
HOUSING_HEIGHT = 40.0
BACK_DIAMETER = 50.0
WALL_THICKNESS = 3.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 20.0
VENT_SLOT_SPACING_X = 12.0
VENT_SLOT_SPACING_Y = 25.0
VENT_ROWS = 2
VENT_COLS = 5
VENT_DEPTH = 2.0
SCREW_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 1.0

body = s3d.loft("Housing",
    s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), z=0),
    s3d.at(s3d.circle(BACK_DIAMETER), z=HOUSING_HEIGHT))
slots = s3d.at(s3d.extrude("Vent tool", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), VENT_DEPTH + CHAMFER_SIZE),
               on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SLOT_SPACING_X, VENT_SLOT_SPACING_Y))
s3d.cut(body, slots)
mount_radius = BACK_DIAMETER / 2 - WALL_THICKNESS - 5
s3d.hole(body, SCREW_HOLE_DIAMETER, depth=HOUSING_HEIGHT + 2 * CHAMFER_SIZE,
         on=[(mount_radius, 0), (0, mount_radius), (-mount_radius, 0), (0, -mount_radius)])