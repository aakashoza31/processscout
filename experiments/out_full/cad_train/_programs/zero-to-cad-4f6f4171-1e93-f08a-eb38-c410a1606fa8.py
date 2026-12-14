import sand3d as s3d

PLATE_SIZE = 70.0
PLATE_THICKNESS = 8.0
CORNER_FILLET = 5.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 30.0
POCKET_DEPTH_CUT = 4.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 25.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=CORNER_FILLET), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH_CUT, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=0, angle=360).turn(rz=0))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=30)