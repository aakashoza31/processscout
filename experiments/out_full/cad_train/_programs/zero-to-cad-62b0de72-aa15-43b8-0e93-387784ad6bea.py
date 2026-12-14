import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 10.0
WALL_THICKNESS = 4.0
CLEARANCE_HOLE_DIAMETER = 5.6
MARGIN = 5.0
CHAMFER_SIZE = 0.5
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0

plate = s3d.box("plate", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, WALL_THICKNESS), x=BASE_LENGTH / 2 + TAB_LENGTH / 2)
s3d.join(plate, tab)
s3d.chamfer(plate, CHAMFER_SIZE, angle=1.0)
cavity_length = BASE_LENGTH - 2 * WALL_THICKNESS
cavity_width = BASE_WIDTH - 2 * WALL_THICKNESS
hole_x_offset = cavity_length / 2 - MARGIN
hole_y_offset = cavity_width / 2 - MARGIN
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x_offset, 2 * hole_y_offset))