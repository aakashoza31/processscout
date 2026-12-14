import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
HOLE_RADIUS = 4
HOLE_PITCH = 25
HOLE_ROWS = 3
HOLE_COLS = 3
SLOT_WIDTH = 10
SLOT_LENGTH = PLATE_DEPTH * 0.8
CHAMFER_SIZE = 1.0

plate = s3d.extrude("plate", s3d.poly([(-PLATE_WIDTH / 2 + CHAMFER_SIZE, -PLATE_DEPTH / 2), (PLATE_WIDTH / 2 - CHAMFER_SIZE, -PLATE_DEPTH / 2), (PLATE_WIDTH / 2, -PLATE_DEPTH / 2 + CHAMFER_SIZE), (PLATE_WIDTH / 2, PLATE_DEPTH / 2 - CHAMFER_SIZE), (PLATE_WIDTH / 2 - CHAMFER_SIZE, PLATE_DEPTH / 2), (-PLATE_WIDTH / 2 + CHAMFER_SIZE, PLATE_DEPTH / 2), (-PLATE_WIDTH / 2, PLATE_DEPTH / 2 - CHAMFER_SIZE), (-PLATE_WIDTH / 2, -PLATE_DEPTH / 2 + CHAMFER_SIZE)]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
slot_diameter = SLOT_WIDTH / 2
slot_straight_length = SLOT_LENGTH - slot_diameter
slot = s3d.extrude("slot_tool", s3d.slot(slot_straight_length + slot_diameter, slot_diameter), PLATE_THICKNESS + CHAMFER_SIZE * 2)
s3d.cut(plate, s3d.at(slot, z=-CHAMFER_SIZE))
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)