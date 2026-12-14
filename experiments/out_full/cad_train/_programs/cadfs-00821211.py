import sand3d as s3d

PLATE_WIDTH = 180.0
PLATE_HEIGHT = 120.0
PLATE_THICKNESS = 10.0
PLATE_OFFSET = 25.0
CLEARANCE_DIAMETER = 3.3
COUNTERBORE_DIAMETER = 6.5
COUNTERBORE_DEPTH = 3.0
EDGE_OFFSET = 5.0
HOLE_PITCH = 34.0
PERIMETER_HOLE_COUNT = 4

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# The long-edge pattern starts at x=5 in the original coordinates, so its centred-grid origin is x=-17.
top = plate.face("top")
long_rows = s3d.grid(PERIMETER_HOLE_COUNT, 1, HOLE_PITCH, on=top).move(x=-17, y=PLATE_HEIGHT / 2 - EDGE_OFFSET)
long_other = s3d.grid(PERIMETER_HOLE_COUNT, 1, HOLE_PITCH, on=top).move(x=-17, y=-PLATE_HEIGHT / 2 + EDGE_OFFSET)
short_left = s3d.grid(1, 3, 0, (PLATE_HEIGHT - 2 * EDGE_OFFSET) / 2, on=top).move(x=-PLATE_WIDTH / 2 + EDGE_OFFSET)
short_right = s3d.grid(1, 3, 0, (PLATE_HEIGHT - 2 * EDGE_OFFSET) / 2, on=top).move(x=PLATE_WIDTH / 2 - EDGE_OFFSET)
perimeter = long_rows + long_other + short_left + short_right
s3d.hole(plate, CLEARANCE_DIAMETER, on=perimeter, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(plate, CLEARANCE_DIAMETER, on=top)
