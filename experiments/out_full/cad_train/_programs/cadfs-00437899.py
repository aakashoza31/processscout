import sand3d as s3d

PLATE_LEFT = -38.26
PLATE_RIGHT = 114.14
PLATE_BOTTOM = -23.54
PLATE_TOP = 65.36
PLATE_THICKNESS = 2.54
SLOT_LEFT = 70.57
SLOT_RIGHT = 98.51

PLATE_WIDTH = PLATE_RIGHT - PLATE_LEFT
PLATE_HEIGHT = PLATE_TOP - PLATE_BOTTOM
PLATE_CENTER_X = (PLATE_LEFT + PLATE_RIGHT) / 2
PLATE_CENTER_Y = (PLATE_BOTTOM + PLATE_TOP) / 2
SLOT_WIDTH = SLOT_RIGHT - SLOT_LEFT
SLOT_CENTER_X = (SLOT_LEFT + SLOT_RIGHT) / 2 - PLATE_CENTER_X

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
top = plate.face("top")
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 2.54), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=-10.16 - PLATE_CENTER_Y + 1.27))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 2.54), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=-2.54 - PLATE_CENTER_Y + 1.27))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 5.08), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=7.62 - PLATE_CENTER_Y + 2.54))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 5.08), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=15.24 - PLATE_CENTER_Y + 2.54))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 5.08), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=22.86 - PLATE_CENTER_Y + 2.54))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 5.08), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=30.48 - PLATE_CENTER_Y + 2.54))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 2.54), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=43.18 - PLATE_CENTER_Y + 1.27))
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, 2.54), depth=PLATE_THICKNESS, on=top.move(x=SLOT_CENTER_X, y=50.8 - PLATE_CENTER_Y + 1.27))