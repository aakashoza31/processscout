import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET = 1.5
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 10.0
FRAME_WALL = 4.0
FRAME_FILLET = 1.0
FRAME_CHAMFER = 0.8
HOLE_DIA = 3.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 20.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
frame = s3d.extrude("Frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, r=FRAME_FILLET), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS)
inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL
inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL
s3d.pocket(frame, s3d.rect(inner_length, inner_width, r=FRAME_FILLET), depth=FRAME_HEIGHT)
s3d.chamfer(frame, FRAME_CHAMFER, edges="top")
s3d.join(base, frame)
s3d.hole(base, HOLE_DIA, on=s3d.grid(3, 3, HOLE_SPACING_X, HOLE_SPACING_Y))