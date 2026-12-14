import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
SLOT_GAP = 5.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 2.0
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 5
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 2.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS), y=1.25)
slots = s3d.at(s3d.extrude("slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2), x=-(SLOT_WIDTH + SLOT_GAP) / 2, y=1.25, z=-1)
slot_right = s3d.at(s3d.extrude("slot_right", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2), x=(SLOT_WIDTH + SLOT_GAP) / 2, y=1.25, z=-1)
s3d.cut(plate, slots, slot_right)
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=-((HOLE_COLS - 1) * HOLE_PITCH_X) / 2, y=1.25 - ((HOLE_ROWS - 1) * HOLE_PITCH_Y) / 2)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=holes)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_THICKNESS / 2, RIB_HEIGHT), y=-PLATE_DEPTH / 2 - PLATE_THICKNESS / 4 + 1.25, z=PLATE_THICKNESS / 2 + RIB_OFFSET - RIB_HEIGHT)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")