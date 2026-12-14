import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 5.0
FRAME_WALL_THICKNESS = 4.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 12.0
CHAMFER_BASE = 0.5
CHAMFER_FRAME = 0.3

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_BASE), BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, chamfer=CHAMFER_FRAME), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS
s3d.pocket(base, s3d.rect(inner_length, inner_width), depth=FRAME_HEIGHT, on=base.face("top"))
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_HEIGHT, FRAME_HEIGHT), x=FRAME_OUTER_LENGTH / 2 - NOTCH_WIDTH / 2, y=0, z=BASE_THICKNESS)
s3d.cut(base, notch)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(5, 1, HOLE_SPACING, 0).move(y=0).move(z=BASE_THICKNESS + FRAME_HEIGHT - 0.2))