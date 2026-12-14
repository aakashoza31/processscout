import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 10.0
SLOT_OFFSET = 25.0
CORNER_PADDING = 12.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 0.8
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 2.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slots = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slots, on=[s3d.Frame((SLOT_OFFSET, 0, 0)), s3d.Frame((-SLOT_OFFSET, 0, 0)), s3d.Frame((0, SLOT_OFFSET, 0), normal=(0, 0, 1)), s3d.Frame((0, -SLOT_OFFSET, 0), normal=(0, 0, 1))]))
mounts = s3d.grid(2, 2, PLATE_LENGTH - CORNER_PADDING, PLATE_WIDTH - CORNER_PADDING)
s3d.hole(plate, CBORE_RADIUS, on=mounts, cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH))