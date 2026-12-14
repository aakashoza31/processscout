import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 4
SLOT_LENGTH = 70
SLOT_WIDTH = 5
HOLE_RADIUS = 3
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 20
NUM_HOLES_X = 4
NUM_HOLES_Y = 3
FILLET_RADIUS = 2
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(NUM_HOLES_X, 1, HOLE_PITCH_X).move(y=-HOLE_PITCH_Y))
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(NUM_HOLES_X, 1, HOLE_PITCH_X).move(x=HOLE_PITCH_X / 2, y=0))
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(NUM_HOLES_X, 1, HOLE_PITCH_X).move(y=HOLE_PITCH_Y))
s3d.cut(plate, s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2, both=True))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")