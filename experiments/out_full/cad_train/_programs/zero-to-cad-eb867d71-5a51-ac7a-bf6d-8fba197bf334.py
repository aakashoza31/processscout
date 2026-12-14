import sand3d as s3d

OUTER_X = 80.0
OUTER_Y = 80.0
BLOCK_THICKNESS = 12.0
TAB_HEIGHT = 6.0
TAB_WIDTH = 30.0
CENTRAL_HOLE_DIAMETER = 20.0
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_COUNT = 6
CLEARANCE_HOLE_RADIUS = 30.0
CHAMFER_SIZE = 1.0
EDGE_FILLET_RADIUS = 2.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 4.0
POCKET_SPACING = 5.0

part = s3d.extrude("part", s3d.poly([(-OUTER_X / 2, -OUTER_Y / 2), (OUTER_X / 2, -OUTER_Y / 2), (OUTER_X / 2, OUTER_Y / 2 - TAB_HEIGHT), (TAB_WIDTH / 2, OUTER_Y / 2 - TAB_HEIGHT), (TAB_WIDTH / 2, OUTER_Y / 2), (-TAB_WIDTH / 2, OUTER_Y / 2), (-TAB_WIDTH / 2, OUTER_Y / 2 - TAB_HEIGHT), (-OUTER_X / 2, OUTER_Y / 2 - TAB_HEIGHT)]), BLOCK_THICKNESS)
s3d.soften(part, EDGE_FILLET_RADIUS, angle=20.0)
s3d.hole(part, CENTRAL_HOLE_DIAMETER, on=(0, 0), csk=(CENTRAL_HOLE_DIAMETER + 2 * CHAMFER_SIZE, 90.0))
s3d.hole(part, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(CLEARANCE_HOLE_COUNT, CLEARANCE_HOLE_RADIUS))
pocket_x_offset = (2 * POCKET_LENGTH + POCKET_SPACING) / 2
pocket_y_offset = (2 * POCKET_WIDTH + POCKET_SPACING) / 2
pocket_frames = s3d.grid(2, 2, 2 * pocket_x_offset, 2 * pocket_y_offset).move(x=-pocket_x_offset, y=-pocket_y_offset)
s3d.pocket(part, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.grid(2, 2, 2 * pocket_x_offset, 2 * pocket_y_offset, on=part.face("bottom")))