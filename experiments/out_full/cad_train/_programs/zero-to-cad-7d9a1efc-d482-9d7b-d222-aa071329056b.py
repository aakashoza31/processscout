import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 50.0
FRAME_THICKNESS = 8.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 15.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 2
BLIND_HOLE_DEPTH = 4.0
CHAMFER_SIZE = 1.0

plate = s3d.box("base_plate", FRAME_LENGTH, FRAME_WIDTH, FRAME_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=FRAME_THICKNESS + BOSS_HEIGHT))
slot_left_x = -FRAME_LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
slot_right_x = FRAME_LENGTH / 2 - SLOT_OFFSET - SLOT_LENGTH / 2
slot = s3d.box("slot_tool", SLOT_LENGTH, SLOT_WIDTH, FRAME_THICKNESS * 2)
s3d.cut(plate, s3d.at(slot, x=slot_left_x), s3d.at(s3d.copy(slot), x=slot_right_x))
boss = s3d.at(s3d.cylinder("central_boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=FRAME_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")