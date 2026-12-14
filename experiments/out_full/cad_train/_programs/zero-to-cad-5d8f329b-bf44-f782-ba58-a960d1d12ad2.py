import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 60.0
CASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BOARD_LENGTH = 70.0
BOARD_WIDTH = 50.0
BOARD_DEPTH = 1.5
RIB_THICKNESS = 1.5
RIB_HEIGHT = 10.0
RIB_SPACING = 10.0
CHAMFER_SIZE = 0.3
LATCH_THICKNESS = 1.5
LATCH_WIDTH = 12.0
LATCH_HEIGHT = 8.0
SEAL_FILLET = 0.8

CLEARANCE = WALL_THICKNESS / 10.0
INNER_LENGTH = CASE_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = CASE_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = CASE_HEIGHT + 2 * CLEARANCE
RIB_COUNT = int((CASE_HEIGHT - 2 * WALL_THICKNESS) // RIB_SPACING) + 1

case = s3d.box("case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
opening = s3d.at(s3d.box("opening", INNER_LENGTH, INNER_WIDTH, INNER_HEIGHT), z=CASE_HEIGHT / 2 - INNER_HEIGHT / 2)
s3d.cut(case, opening)

rib_x = CASE_LENGTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2 + CLEARANCE
rib_z = CASE_HEIGHT - WALL_THICKNESS - RIB_HEIGHT
rib_profile = s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
rib_layout = s3d.grid(1, RIB_COUNT, 0, RIB_SPACING)
ribs_right = s3d.at(s3d.copy(rib_profile), x=rib_x, z=rib_z, on=rib_layout)
ribs_left = s3d.at(rib_profile, x=-rib_x, z=rib_z, on=rib_layout)
s3d.join(case, ribs_right, ribs_left)

latch = s3d.at(s3d.box("latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_HEIGHT), y=CASE_WIDTH / 2 - LATCH_THICKNESS / 2, z=CASE_HEIGHT - LATCH_HEIGHT)
s3d.join(case, latch)
s3d.chamfer(case, CHAMFER_SIZE, angle=30)
