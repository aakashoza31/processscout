import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_LENGTH = 20.0
RIB_SPACING_X = 15.0
RIB_SPACING_Y = 12.0
RIB_COUNT_X = 3
RIB_COUNT_Y = 3
VENT_HOLE_DIA = 3.0
VENT_ROWS = 4
VENT_COLS = 5
VENT_MARGIN = 8.0
CORNER_HOLE_DIA = 4.0
CORNER_HOLE_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), on=s3d.grid(RIB_COUNT_X, RIB_COUNT_Y, RIB_SPACING_X, RIB_SPACING_Y).move(z=PLATE_THICKNESS))
plate = s3d.join(plate, ribs)
vent_spacing_x = (PLATE_WIDTH - 2 * VENT_MARGIN) / (VENT_COLS - 1)
vent_spacing_y = (PLATE_LENGTH - 2 * VENT_MARGIN) / (VENT_ROWS - 1)
vent_origin_x = -PLATE_WIDTH / 2 + VENT_MARGIN
vent_origin_y = -PLATE_LENGTH / 2 + VENT_MARGIN
vents = s3d.grid(VENT_COLS, VENT_ROWS, vent_spacing_x, vent_spacing_y).move(x=vent_origin_x + (VENT_COLS - 1) * vent_spacing_x / 2, y=vent_origin_y + (VENT_ROWS - 1) * vent_spacing_y / 2)
s3d.hole(plate, VENT_HOLE_DIA, on=vents)
corners = s3d.grid(2, 2, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET)
s3d.hole(plate, CORNER_HOLE_DIA, on=corners)