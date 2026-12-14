import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
SHELL_DEPTH = 12.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 2.0
SLOT_ROWS = 4
SLOT_COLUMNS = 6
SLOT_DEPTH = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0

INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
SLOT_PITCH_X = (INNER_WIDTH - SLOT_COLUMNS * SLOT_WIDTH) / (SLOT_COLUMNS + 1)
SLOT_PITCH_Y = (INNER_HEIGHT - SLOT_ROWS * SLOT_HEIGHT) / (SLOT_ROWS + 1)
CAVITY_DEPTH = SHELL_DEPTH - WALL_THICKNESS

cover = s3d.box("Cover", OUTER_WIDTH, OUTER_HEIGHT, SHELL_DEPTH)
s3d.chamfer(cover, CHAMFER_SIZE, angle=30)
cavity = s3d.box("Cavity", INNER_WIDTH, INNER_HEIGHT, CAVITY_DEPTH)
s3d.cut(cover, cavity)

slot_pitch_x = SLOT_WIDTH + SLOT_PITCH_X
slot_pitch_y = SLOT_HEIGHT + SLOT_PITCH_Y
slot_start_x = -INNER_WIDTH / 2 + SLOT_PITCH_X + SLOT_WIDTH / 2
slot_start_y = -INNER_HEIGHT / 2 + SLOT_PITCH_Y + SLOT_HEIGHT / 2
slot_frames = s3d.grid(SLOT_COLUMNS, SLOT_ROWS, slot_pitch_x, slot_pitch_y).move(x=slot_start_x + (SLOT_COLUMNS - 1) * slot_pitch_x / 2, y=slot_start_y + (SLOT_ROWS - 1) * slot_pitch_y / 2)
slot_tool = s3d.box("VentSlot", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + WALL_THICKNESS)
slot_tools = s3d.at(slot_tool, on=slot_frames, z=SHELL_DEPTH - SLOT_DEPTH - WALL_THICKNESS / 2)
s3d.cut(cover, slot_tools)

NUM_RIBS = int((INNER_WIDTH - RIB_THICKNESS) / RIB_SPACING) + 1
rib_start_x = -INNER_WIDTH / 2 + RIB_THICKNESS / 2
rib_frames = s3d.grid(NUM_RIBS, 1, RIB_SPACING, 0).move(x=rib_start_x + (NUM_RIBS - 1) * RIB_SPACING / 2, y=OUTER_HEIGHT / 2 - WALL_THICKNESS / 2)
rib = s3d.box("Rib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=rib_frames, z=SHELL_DEPTH / 2 - RIB_HEIGHT / 2)
s3d.join(cover, ribs)

hole_frames = s3d.grid(2, 1, MOUNT_HOLE_SPACING, 0).move(y=-OUTER_HEIGHT / 2 + WALL_THICKNESS / 2, z=SHELL_DEPTH / 2)
s3d.hole(cover, MOUNT_HOLE_DIA, on=hole_frames, depth=WALL_THICKNESS + 0.1)