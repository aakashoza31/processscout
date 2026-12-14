import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET_VERTICAL = 2.0
BASE_FILLET_BOTTOM = 1.0
FRAME_MARGIN = 8.0
FRAME_HEIGHT = 8.0
FRAME_CHAMFER = 0.8
HOLE_RADIUS = 3.0
HOLE_DEPTH = 4.0
HOLE_FILLET_RADIUS = 0.5
RIB_WIDTH = 10.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 3.0

inner_margin = FRAME_MARGIN + 6.0
frame_length = BASE_LENGTH - 2 * FRAME_MARGIN
frame_width = BASE_WIDTH - 2 * FRAME_MARGIN
opening_length = BASE_LENGTH - 2 * inner_margin
opening_width = BASE_WIDTH - 2 * inner_margin

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.soften(base, BASE_FILLET_VERTICAL)
frame = s3d.at(s3d.extrude("frame", s3d.rect(frame_length, frame_width), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.pocket(frame, s3d.rect(opening_length, opening_width), depth=FRAME_HEIGHT)
s3d.chamfer(frame, FRAME_CHAMFER)
s3d.join(base, frame)