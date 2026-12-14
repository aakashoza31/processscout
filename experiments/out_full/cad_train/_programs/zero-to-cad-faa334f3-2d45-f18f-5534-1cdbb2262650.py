import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 30.0
SLOT_OFFSET = 20.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_SPACING = 60.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
slot_offset_x = BASE_LENGTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2
top = plate.face("top")
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BASE_THICKNESS, on=s3d.grid(2, 1, 2 * slot_offset_x, on=top))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, BASE_WIDTH - 2 * SLOT_OFFSET), RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(plate, ribs)