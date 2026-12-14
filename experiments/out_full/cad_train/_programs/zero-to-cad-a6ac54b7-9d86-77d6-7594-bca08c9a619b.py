import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
CUTOUT_WIDTH = 40.0
CUTOUT_DEPTH = 30.0
HOLE_RADIUS = 3.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
opening = s3d.extrude("Opening cutter", s3d.rect(CUTOUT_WIDTH, CUTOUT_DEPTH), PLATE_THICKNESS / 2 + 0.1)
s3d.cut(plate, opening)
slot = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS / 2 + 0.1)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_RADIUS * 2, depth=PLATE_THICKNESS / 2 + 0.1, on=s3d.grid(2, 2, HOLE_OFFSET_X * 2, HOLE_OFFSET_Y * 2, on=plate.face("bottom")))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")