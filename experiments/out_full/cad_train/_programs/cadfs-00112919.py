import sand3d as s3d

WIDTH = 56
HEIGHT = 116
THICKNESS = 10
CORNER_RADIUS = 8
HOLE_X = -15.25
HOLE_RADIUS = 1.75
HOLE_DEPTH = 13
SLOT_LEFT_CENTER = 6.5
SLOT_RIGHT_CENTER = 16.5
SLOT_RADIUS = 1.5
SLOT_PROJECTION = 0.3

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((HOLE_X, HEIGHT / 2, THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1)))
slot = s3d.extrude("Raised capsule", s3d.slot(SLOT_RIGHT_CENTER - SLOT_LEFT_CENTER + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), SLOT_PROJECTION)
slot = s3d.at(slot, x=(SLOT_LEFT_CENTER + SLOT_RIGHT_CENTER) / 2, y=HEIGHT / 2, z=THICKNESS / 2, rx=-90)
s3d.join(plate, slot)