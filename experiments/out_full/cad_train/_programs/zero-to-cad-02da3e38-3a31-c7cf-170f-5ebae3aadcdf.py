import sand3d as s3d

CENTRAL_WIDTH = 20
EXTENSION_LENGTH = 30
THICKNESS = 10
CHAMFER_SIZE = 1
HOLE_DIAMETER = 4
HOLE_SPACING = 8
HOLE_ROWS = 3
HOLE_COLS = 3

half_width = CENTRAL_WIDTH / 2
outline = [(-half_width - EXTENSION_LENGTH, -half_width), (-half_width - EXTENSION_LENGTH, half_width), (-half_width, half_width), (-half_width, half_width + EXTENSION_LENGTH), (half_width, half_width + EXTENSION_LENGTH), (half_width, half_width), (half_width + EXTENSION_LENGTH, half_width), (half_width + EXTENSION_LENGTH, -half_width), (half_width, -half_width), (half_width, -half_width - EXTENSION_LENGTH), (-half_width, -half_width - EXTENSION_LENGTH), (-half_width, -half_width)]
plate = s3d.extrude("CrossSection", s3d.poly(outline), THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))