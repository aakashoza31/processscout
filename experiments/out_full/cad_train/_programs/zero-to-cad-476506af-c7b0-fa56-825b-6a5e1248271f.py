import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 2.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 2.0
VENT_ROWS = 5
VENT_COLUMNS = 4
PIN_HOLE_DIAMETER = 2.0
PIN_HOLE_DEPTH = 8.0
PIN_HOLE_GRID_X = 3
PIN_HOLE_GRID_Y = 2
CHAMFER_DISTANCE = 1.0

housing = s3d.box("housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
interior = s3d.box("interior", HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT + 2 * WALL_THICKNESS)
interior = s3d.at(interior, z=-WALL_THICKNESS)
s3d.cut(housing, interior)

vent_pitch_x = (HOUSING_WIDTH - 2 * WALL_THICKNESS - VENT_COLUMNS * VENT_SLOT_WIDTH) / (VENT_COLUMNS - 1) + VENT_SLOT_WIDTH
vent_pitch_y = (HOUSING_HEIGHT - 2 * WALL_THICKNESS - VENT_ROWS * VENT_SLOT_HEIGHT) / (VENT_ROWS - 1) + VENT_SLOT_HEIGHT
vent_pattern = s3d.grid(VENT_COLUMNS, VENT_ROWS, vent_pitch_x, vent_pitch_y).move(z=WALL_THICKNESS + VENT_SLOT_HEIGHT / 2)
vent_tool = s3d.box("vent", VENT_SLOT_WIDTH, WALL_THICKNESS * 3, VENT_SLOT_HEIGHT)
vent_tool = s3d.at(vent_tool, y=-HOUSING_WIDTH / 2)
s3d.cut(housing, s3d.at(vent_tool, on=vent_pattern))

pin_pitch_x = (HOUSING_LENGTH - 2 * WALL_THICKNESS - (PIN_HOLE_GRID_X - 1) * PIN_HOLE_DIAMETER) / (PIN_HOLE_GRID_X - 1) + PIN_HOLE_DIAMETER
pin_pitch_y = (HOUSING_WIDTH - 2 * WALL_THICKNESS - (PIN_HOLE_GRID_Y - 1) * PIN_HOLE_DIAMETER) / (PIN_HOLE_GRID_Y - 1) + PIN_HOLE_DIAMETER
pin_frames = s3d.grid(PIN_HOLE_GRID_X, PIN_HOLE_GRID_Y, pin_pitch_x, pin_pitch_y).move(z=HOUSING_HEIGHT - PIN_HOLE_DEPTH / 2)
s3d.hole(housing, PIN_HOLE_DIAMETER, depth=PIN_HOLE_DEPTH, on=pin_frames)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="side", angle=30)
s3d.at(housing, z=HOUSING_HEIGHT / 2)