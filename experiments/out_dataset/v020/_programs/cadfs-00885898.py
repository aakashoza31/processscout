import sand3d as s3d

PLATE_WIDTH = 45.0
PLATE_HEIGHT = 38.0
PLATE_THICKNESS = 0.5
FLANGE_DEPTH = 10.0
FLANGE_THICKNESS = 0.5
HOLE_RADIUS = 1.5
LARGE_HOLE_RADIUS = 5.0
SLOT_RADIUS = 1.5
SLOT_STRAIGHT = 4.0
FILLET_RADIUS = 0.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
flange = s3d.at(s3d.box("Top flange", PLATE_WIDTH, FLANGE_DEPTH, FLANGE_THICKNESS), y=FLANGE_DEPTH / 2 - PLATE_THICKNESS / 2, z=PLATE_HEIGHT - FLANGE_THICKNESS)
s3d.join(plate, flange)
plate = s3d.at(plate, y=-FLANGE_DEPTH / 2 + PLATE_THICKNESS / 2)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 28).move(x=2.5, y=0.75, z=37.75))
front = s3d.Frame((3.5, -5, 0), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=front.move(y=19))
s3d.pocket(plate, s3d.slot(SLOT_STRAIGHT + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), depth=PLATE_THICKNESS, on=front.move(y=28.5))
s3d.pocket(plate, s3d.slot(SLOT_STRAIGHT + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), depth=PLATE_THICKNESS, on=front.move(y=9.5))
s3d.soften(plate, FILLET_RADIUS)
