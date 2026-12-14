import sand3d as s3d
PLATE_W = 100
PLATE_D = 80
PLATE_H = 6
POCKET_W = 40
POCKET_D = 30
POCKET_H = 3
RING_RADIUS = 30
HOLE_RADIUS = 4
HOLE_COUNT = 12
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_ROWS = 2
SLOT_COLS = 4
SLOT_PITCH_X = 25
SLOT_PITCH_Y = 30
SLOT_OFFSET = 12.5
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2

plate = s3d.extrude("plate", s3d.rect(PLATE_W, PLATE_D, r=FILLET_RADIUS), PLATE_H)
s3d.pocket(plate, s3d.rect(POCKET_W, POCKET_D), depth=POCKET_H, on=plate.face("top"))
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, RING_RADIUS))
slot_tool = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_H + PLATE_H / 2, both=True)
slot_cuts = s3d.at(slot_tool, on=s3d.grid(SLOT_COLS, SLOT_ROWS, SLOT_PITCH_X, SLOT_PITCH_Y, stagger=True))
s3d.cut(plate, slot_cuts)