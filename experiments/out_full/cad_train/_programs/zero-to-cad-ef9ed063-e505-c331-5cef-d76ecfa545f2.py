import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
BORE_DIAMETER = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 28.0
SLOT_SPACING = 24.0
NUM_SLOTS = 2
CHAMFER_SIZE = 1.0

plate = s3d.extrude("octagonal_plate", s3d.polygon(8, OUTER_DIAMETER), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.hole(plate, BORE_DIAMETER)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=PLATE_THICKNESS / 2, on=s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING))