import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 10.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3
SLOT_WIDTH = 4.0
SLOT_LENGTH = 45.0
SLOT_SPACING_Y = 15.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
slot_tool = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3)
slots = s3d.at(slot_tool, z=-PLATE_THICKNESS, on=s3d.grid(1, 2, 0, 2 * SLOT_SPACING_Y))
s3d.cut(plate, slots)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
