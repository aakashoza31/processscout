import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET = 1.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 12.0
FRAME_WALL = 4.0
FRAME_FILLET = 2.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 4.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
frame_outer = s3d.extrude("frame outer", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, r=FRAME_FILLET), FRAME_HEIGHT)
frame_inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL
frame_inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL
frame_inner = s3d.extrude("frame inner tool", s3d.rect(frame_inner_length, frame_inner_width, r=FRAME_FILLET), FRAME_HEIGHT)
frame = s3d.cut(frame_outer, frame_inner)
s3d.chamfer(frame, CHAMFER_DIST, edges="top")
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 30.0, 20.0))