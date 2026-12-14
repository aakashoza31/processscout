import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
BASE_FILLET = 1.5
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 20.0
FRAME_HEIGHT = 8.0
FRAME_FILLET = 0.8
HOLE_ROWS = 4
HOLE_COLS = 4
HOLE_SPACING = 15.0
HOLE_DIAMETER = 4.0
TOP_FILLET = 1.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.circle(2 * FRAME_OUTER_RADIUS), FRAME_HEIGHT)
inner = s3d.extrude("frame_inner_tool", s3d.circle(2 * FRAME_INNER_RADIUS), FRAME_HEIGHT)
s3d.cut(frame, inner)
s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))