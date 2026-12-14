import sand3d as s3d

HALF_WIDTH = 25
END_CENTER = 175
PLATE_THICKNESS = 3
HOLE_RADIUS = 3
SLOT_LOWER_CENTER = 0
SLOT_UPPER_CENTER = 100

plate = s3d.extrude("Plate", s3d.slot(2 * END_CENTER + 2 * HALF_WIDTH, 2 * HALF_WIDTH), PLATE_THICKNESS, on=s3d.Frame().turn(rz=90))
s3d.hole(plate, 2 * HOLE_RADIUS, depth=PLATE_THICKNESS, on=s3d.Frame((0, END_CENTER, 0)))
s3d.hole(plate, 2 * HOLE_RADIUS, depth=PLATE_THICKNESS, on=s3d.Frame((0, SLOT_LOWER_CENTER, 0)))
s3d.hole(plate, 2 * HOLE_RADIUS, depth=PLATE_THICKNESS, on=s3d.Frame((0, SLOT_UPPER_CENTER, 0)))
s3d.pocket(plate, s3d.rect(2 * HOLE_RADIUS, SLOT_UPPER_CENTER - SLOT_LOWER_CENTER), depth=PLATE_THICKNESS, on=plate.face("top").move(y=(SLOT_LOWER_CENTER + SLOT_UPPER_CENTER) / 2))