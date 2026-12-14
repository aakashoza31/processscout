import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
CYLINDER_RADIUS = 15.0
CYLINDER_HEIGHT = 8.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 100.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0
CORNER_HOLE_OFFSET = 12.0
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 4.0
CBORE_DEPTH = 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, CBORE_RADIUS, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET), cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH))
cutter = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE)
slots = s3d.at(cutter, on=s3d.ring(2, 0, start=45, angle=90))
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
boss = s3d.at(s3d.cylinder("raised cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), on=plate.face("top"))