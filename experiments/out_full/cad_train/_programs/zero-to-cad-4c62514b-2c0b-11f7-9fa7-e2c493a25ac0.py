import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
MARGIN = 10.0
HOLE_DIAMETER = 3.0
HOLE_ROWS = 4
HOLE_COLS = 5
HOLE_DEPTH = 2.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(PLATE_LENGTH - 20.0, PLATE_WIDTH - 20.0), PLATE_THICKNESS)
s3d.cut(plate, opening)
groove = s3d.extrude("groove", s3d.rect(PLATE_LENGTH - 2 * GROOVE_WIDTH, PLATE_WIDTH - 2 * GROOVE_WIDTH, chamfer=GROOVE_DEPTH), GROOVE_DEPTH)
s3d.cut(plate, groove)
rib_x = s3d.at(s3d.extrude("rib_x", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * GROOVE_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.extrude("rib_y", s3d.rect(PLATE_WIDTH - 2 * GROOVE_WIDTH, RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib_x, rib_y)
spacing_x = (PLATE_LENGTH - 2 * MARGIN) / (HOLE_COLS - 1)
spacing_y = (PLATE_WIDTH - 2 * MARGIN) / (HOLE_ROWS - 1)
frames = s3d.grid(HOLE_COLS, HOLE_ROWS, spacing_x, spacing_y).move(z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=frames)