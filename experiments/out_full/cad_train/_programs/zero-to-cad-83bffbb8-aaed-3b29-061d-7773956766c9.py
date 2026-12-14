import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_HEIGHT = 20.0
WALL_THICKNESS = 6.0
CORNER_RADIUS = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
HOLE_COLS = 2
CHAMFER_DIM = 1.0
RIB_WIDTH = 3.0
RIB_HEIGHT = BASE_HEIGHT

inner_width = BASE_WIDTH - 2 * WALL_THICKNESS
inner_length = BASE_LENGTH - 2 * WALL_THICKNESS
frame = s3d.extrude("Frame", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_HEIGHT)
s3d.pocket(frame, s3d.rect(inner_width, inner_length), depth=BASE_HEIGHT, on=frame.face("top"))
s3d.chamfer(frame, CHAMFER_DIM, edges="top")
right_x = BASE_WIDTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, inner_length, RIB_HEIGHT), x=right_x)
rib_pair = [rib, s3d.transform(s3d.copy(rib), mirror="x")]
s3d.join(frame, rib_pair)