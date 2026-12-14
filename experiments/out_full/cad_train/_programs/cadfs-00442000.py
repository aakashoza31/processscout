import sand3d as s3d

PLATE_WIDTH = 100
PLATE_HEIGHT = 40
EXTRUSION_DEPTH = 20
SLOT_WIDTH = 14.78
SLOT_HEIGHT = 3
SLOT_DEPTH = 5
SLOT_X = -28.12
SLOT_Y = 12.65

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), EXTRUSION_DEPTH)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=plate.face("top").move(x=SLOT_X, y=SLOT_Y))