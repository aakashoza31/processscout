import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
BASE_HEIGHT = 6.0
CAVITY_DEPTH = 4.0
VENT_WIDTH = 5.0
VENT_HEIGHT = 30.0
VENT_DEPTH = 2.0
MOUNT_HOLE_DIA = 3.0
MOUNT_ROWS = 2
MOUNT_COLS = 3
MOUNT_SPACING_X = 20.0
MOUNT_SPACING_Y = 15.0
CHAMFER_DIST = 0.5

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_length = inner_length - 2 * WALL_THICKNESS
cavity_width = inner_width - 2 * WALL_THICKNESS
cavity_floor_z = BASE_HEIGHT - CAVITY_DEPTH
cavity_cutter_height = OUTER_HEIGHT - cavity_floor_z + WALL_THICKNESS
cavity_cutter_z = (cavity_floor_z + OUTER_HEIGHT) / 2

part = s3d.extrude("enclosure", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, chamfer=CHAMFER_DIST), OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity_cutter", cavity_length, cavity_width, cavity_cutter_height), z=cavity_cutter_z - cavity_cutter_height / 2)
s3d.cut(part, cavity)
vent_cutter_depth = VENT_WIDTH + WALL_THICKNESS
vent_y = OUTER_WIDTH / 2 - vent_cutter_depth / 2
vent = s3d.at(s3d.box("vent_cutter", VENT_DEPTH, vent_cutter_depth, VENT_HEIGHT), y=vent_y, z=OUTER_HEIGHT / 2 - VENT_HEIGHT / 2)
s3d.cut(part, vent)
s3d.hole(part, MOUNT_HOLE_DIA, depth=OUTER_HEIGHT + WALL_THICKNESS, on=s3d.grid(MOUNT_COLS, MOUNT_ROWS, MOUNT_SPACING_X, MOUNT_SPACING_Y).move(z=OUTER_HEIGHT))