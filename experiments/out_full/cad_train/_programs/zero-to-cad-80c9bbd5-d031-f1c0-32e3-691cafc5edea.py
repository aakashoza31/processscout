import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_WALL_THICKNESS = 5.0
HOLE_DIAMETER = 4.5
HOLE_SPACING = 12.0
NUM_HOLES = 6
CHAMFER_SIZE = 0.8
FILLET_VERTICAL = 1.5
FILLET_TOP = 2.0

frame_inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
frame_inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS
total_height = BASE_THICKNESS + FRAME_HEIGHT

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, FILLET_VERTICAL, edges="side")
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom", angle=45)
frame = s3d.at(s3d.box("Raised frame", FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(frame, FILLET_TOP, edges="top")
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(frame_inner_length, frame_inner_width), depth=FRAME_HEIGHT, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, depth=total_height, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))