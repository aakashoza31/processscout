import sand3d as s3d

CELL_WIDTH = 27.55
CELL_COUNT = 2
OUTER_HALF_WIDTH = 13.775
BODY_DEPTH = 8.2
PAD_DEPTH = 1.8
HOLE_RADIUS = 13.1
TAB_PROJECTION = 1.4
TAB_WIDTH = 3.0
TAB_Y_INNER = 8.275
TAB_Y_OUTER = 11.275
TAB_X_INNER = 8.275
TAB_X_OUTER = 11.275
CORNER_INNER = 6.0
CORNER_OUTER = OUTER_HALF_WIDTH

BASE_WIDTH = (CELL_COUNT - 1) * CELL_WIDTH + 2 * OUTER_HALF_WIDTH
TAB_X = (TAB_X_INNER + TAB_X_OUTER) / 2
TAB_Y = (TAB_Y_INNER + TAB_Y_OUTER) / 2
CORNER_SIZE = CORNER_OUTER - CORNER_INNER
CORNER_OFFSET = (CORNER_INNER + CORNER_OUTER) / 2
CELLS = s3d.grid(CELL_COUNT, 1, CELL_WIDTH)

frame = s3d.extrude("Frame", s3d.rect(BASE_WIDTH, 2 * OUTER_HALF_WIDTH), BODY_DEPTH)
s3d.join(frame, s3d.at(s3d.box("Side tabs", TAB_X_OUTER - TAB_X_INNER, 2 * OUTER_HALF_WIDTH, BODY_DEPTH), on=CELLS.move(x=TAB_X)))
s3d.join(frame, s3d.at(s3d.box("Opposite side tabs", TAB_X_OUTER - TAB_X_INNER, 2 * OUTER_HALF_WIDTH, BODY_DEPTH), on=CELLS.move(x=-TAB_X)))
s3d.join(frame, s3d.at(s3d.box("End tabs", TAB_WIDTH, TAB_Y_OUTER - TAB_Y_INNER, BODY_DEPTH), on=CELLS.move(y=TAB_Y)))
s3d.join(frame, s3d.at(s3d.box("Opposite end tabs", TAB_WIDTH, TAB_Y_OUTER - TAB_Y_INNER, BODY_DEPTH), on=CELLS.move(y=-TAB_Y)))
pads = s3d.at(s3d.box("Corner pads", CORNER_SIZE, CORNER_SIZE, PAD_DEPTH), on=CELLS.move(x=CORNER_OFFSET, y=CORNER_OFFSET), z=BODY_DEPTH)
pads_other = s3d.at(s3d.box("Opposite corner pads", CORNER_SIZE, CORNER_SIZE, PAD_DEPTH), on=CELLS.move(x=-CORNER_OFFSET, y=CORNER_OFFSET), z=BODY_DEPTH)
pads_back = s3d.at(s3d.box("Back corner pads", CORNER_SIZE, CORNER_SIZE, PAD_DEPTH), on=CELLS.move(x=CORNER_OFFSET, y=-CORNER_OFFSET), z=BODY_DEPTH)
pads_back_other = s3d.at(s3d.box("Back opposite pads", CORNER_SIZE, CORNER_SIZE, PAD_DEPTH), on=CELLS.move(x=-CORNER_OFFSET, y=-CORNER_OFFSET), z=BODY_DEPTH)
s3d.join(frame, pads, pads_other, pads_back, pads_back_other)
s3d.hole(frame, 2 * HOLE_RADIUS, on=CELLS)