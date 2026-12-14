import sand3d as s3d

BASE_LENGTH = 100.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 10.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 20.0
HOLE_DIAMETER = 5.0
HOLE_PITCH = 40.0
TOOTH_WIDTH = 6.0
TOOTH_HEIGHT = 8.0
TOOTH_SPACING = 12.0
NUM_TEETH = int(BASE_LENGTH / TOOTH_SPACING)
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 5.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_HEIGHT, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
s3d.hole(plate, SLOT_WIDTH, on=(0, 0), depth=BASE_THICKNESS)
# Extend the slot's straight section into the end caps by using a slot profile pocket.
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH), depth=BASE_THICKNESS)