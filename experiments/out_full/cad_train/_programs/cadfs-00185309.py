import sand3d as s3d

PLATE_WIDTH = 320
PLATE_HEIGHT = 220
PLATE_THICKNESS = 6.2
HOLE_RADIUS = 2.5
HOLE_INSET = 5.5
SLOT_RADIUS = 15
SLOT_DEPTH = 3
NOTCH_HALF_WIDTH = 35
NOTCH_DEPTH = 20
NOTCH_FILLET_RADIUS = 3

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_INSET, PLATE_HEIGHT - 2 * HOLE_INSET))
notch = s3d.extrude("Notch", s3d.rect(NOTCH_HALF_WIDTH * 2, NOTCH_DEPTH, r=NOTCH_FILLET_RADIUS), PLATE_THICKNESS + 2)
notch = s3d.at(notch, y=-PLATE_HEIGHT / 2 + NOTCH_DEPTH / 2, z=-1)
s3d.cut(plate, notch)
slot = s3d.extrude("Slot", s3d.slot(PLATE_HEIGHT, SLOT_RADIUS * 2), SLOT_DEPTH + 1)
slot = s3d.at(slot, y=-PLATE_HEIGHT / 4, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(plate, slot)