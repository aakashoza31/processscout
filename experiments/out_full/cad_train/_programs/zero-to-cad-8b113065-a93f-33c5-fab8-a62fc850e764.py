import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
THICKNESS = 8.0
FRAME_THICKNESS = 10.0
WEB_WIDTH = 8.0
WEB_HEIGHT = 30.0
CHAMFER_SIZE = 2.0
HOLE_CLEARANCE_DIA = 4.5
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3

inner_width = OUTER_WIDTH - 2 * FRAME_THICKNESS
inner_height = OUTER_HEIGHT - 2 * FRAME_THICKNESS
opening_width = (inner_width - WEB_WIDTH) / 2
opening_center_x = WEB_WIDTH / 2 + opening_width / 2
part = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER_SIZE), THICKNESS)
left = s3d.at(s3d.extrude("Left opening tool", s3d.rect(opening_width, inner_height, chamfer=CHAMFER_SIZE), THICKNESS + THICKNESS / 2), x=-opening_center_x, z=-THICKNESS / 4)
right = s3d.at(s3d.extrude("Right opening tool", s3d.rect(opening_width, inner_height, chamfer=CHAMFER_SIZE), THICKNESS + THICKNESS / 2), x=opening_center_x, z=-THICKNESS / 4)
s3d.cut(part, left, right)
s3d.hole(part, HOLE_CLEARANCE_DIA, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))