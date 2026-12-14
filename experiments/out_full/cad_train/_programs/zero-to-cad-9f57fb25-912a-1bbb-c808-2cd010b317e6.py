import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 8.0
FRAME_MARGIN = 6.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_OFFSET_X = 20.0
CHAMFER_SIZE = 0.8

frame_outer_length = BASE_LENGTH - 2 * FRAME_MARGIN
frame_outer_width = BASE_WIDTH - 2 * FRAME_MARGIN
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
frame = s3d.at(s3d.box("frame", frame_outer_length, frame_outer_width, FRAME_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, rib, frame)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-HOLE_OFFSET_X, 0, BASE_THICKNESS + RIB_HEIGHT + FRAME_HEIGHT), (HOLE_OFFSET_X, 0, BASE_THICKNESS + RIB_HEIGHT + FRAME_HEIGHT)])