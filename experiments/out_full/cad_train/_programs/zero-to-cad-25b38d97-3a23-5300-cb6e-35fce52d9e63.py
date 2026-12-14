import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
BASE_THICKNESS = 4
STEP_THICKNESS = 3
STEP_WIDTH = 50
STEP_DEPTH = 40
HOLE_DIAMETER = 5
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 20
GRID_NX = 4
GRID_NY = 2
SLOT_LENGTH = 12
SLOT_CHAMFER = 0.5
CHAMFER_SIZE = 0.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, BASE_THICKNESS)
step = s3d.at(s3d.box("Step", STEP_WIDTH, STEP_DEPTH, STEP_THICKNESS), z=BASE_THICKNESS)
s3d.join(plate, step)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(GRID_NX, GRID_NY, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_width = HOLE_DIAMETER / 2
slot_length = SLOT_LENGTH
slots = s3d.extrude("slot cutter", s3d.slot(slot_length, slot_width), BASE_THICKNESS + STEP_THICKNESS + 2)
slots = s3d.at(slots, x=-HOLE_PITCH_X / 2, z=-1)
slot_right = s3d.at(s3d.copy(slots), x=HOLE_PITCH_X / 2)
s3d.cut(plate, slots, slot_right)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")