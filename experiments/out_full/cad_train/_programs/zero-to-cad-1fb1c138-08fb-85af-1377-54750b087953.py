import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 30.0
WALL = 2.0
BASE_THICKNESS = 4.0
LID_THICKNESS = 3.0
SIDE_OPEN_HEIGHT = 20.0
CHAMFER = 0.5
HINGE_PIN_WIDTH = 6.0
HINGE_PIN_HEIGHT = 8.0
HINGE_PIN_DEPTH = WALL
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 1.0
VENT_ROWS = 6
VENT_COLS = 8
HOLE_DIAMETER = 2.0

inner_width = WIDTH - 2 * WALL
inner_depth = DEPTH - 2 * WALL
inner_height = HEIGHT - WALL - WALL
opening_center_z = (HEIGHT - SIDE_OPEN_HEIGHT) / 2
vent_spacing_x = (WIDTH - 2 * WALL - VENT_COLS * VENT_SLOT_WIDTH) / (VENT_COLS + 1)
vent_spacing_y = (DEPTH - 2 * WALL - VENT_ROWS * VENT_SLOT_HEIGHT) / (VENT_ROWS + 1)
vent_pitch_x = VENT_SLOT_WIDTH + vent_spacing_x
vent_pitch_y = VENT_SLOT_HEIGHT + vent_spacing_y
vent_first_x = -WIDTH / 2 + WALL + vent_spacing_x + VENT_SLOT_WIDTH / 2
vent_first_y = -DEPTH / 2 + WALL + vent_spacing_y + VENT_SLOT_HEIGHT / 2
vent_center_x = vent_first_x + (VENT_COLS - 1) * vent_pitch_x / 2
vent_center_y = vent_first_y + (VENT_ROWS - 1) * vent_pitch_y / 2

shell = s3d.box("enclosure", WIDTH, DEPTH, HEIGHT)
inside = s3d.at(s3d.box("interior", inner_width, inner_depth, inner_height), z=WALL)
s3d.cut(shell, inside)
opening = s3d.at(s3d.box("side opening", WALL * 2, DEPTH - 2 * WALL, SIDE_OPEN_HEIGHT), x=WIDTH / 2 - WALL / 2, z=opening_center_z)
s3d.cut(shell, opening)
vent_tool = s3d.at(s3d.box("vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, LID_THICKNESS + WALL), x=vent_center_x, y=vent_center_y, z=HEIGHT - LID_THICKNESS / 2)
vents = s3d.at(vent_tool, on=s3d.grid(VENT_COLS, VENT_ROWS, vent_pitch_x, vent_pitch_y))
s3d.cut(shell, vents)
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * (WALL + 5), DEPTH - 2 * (WALL + 5)), depth=BASE_THICKNESS + WALL)
s3d.chamfer(shell, CHAMFER, angle=60)