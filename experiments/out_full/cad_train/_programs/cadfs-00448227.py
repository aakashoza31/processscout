import sand3d as s3d

PLATE_WIDTH = 34.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 3.0
OUTER_CORNER_RADIUS = 1.6
SLOT_WIDTH = 3.8
SLOT_LENGTH = 20.0
HOLE_X = 10.0
HOLE_Y = 8.3
HOLE_DIAMETER = 6.5
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, 0.22, edges="top bottom")
slot = s3d.extrude("slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2.0, both=True)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))