import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_LENGTH = 70.0
FRAME_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_WALL = 4.0
LIP_CHAMFER = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = FRAME_LENGTH / 2 - 10.0
HOLE_OFFSET_Y = FRAME_WIDTH / 2 - 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 3
INNER_LENGTH = FRAME_LENGTH - 2 * FRAME_WALL
INNER_WIDTH = FRAME_WIDTH - 2 * FRAME_WALL
RIB_SPACING = INNER_LENGTH / (RIB_COUNT - 1)

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_HEIGHT)
s3d.pocket(frame, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=FRAME_HEIGHT)
s3d.chamfer(frame, LIP_CHAMFER, edges="top")
s3d.at(frame, z=BASE_THICKNESS)
base = s3d.join(base, frame)
rib_left = s3d.at(s3d.box("rib left", RIB_THICKNESS, INNER_WIDTH, RIB_HEIGHT), x=-RIB_SPACING, z=-RIB_HEIGHT)
rib_middle = s3d.at(s3d.box("rib middle", RIB_THICKNESS, INNER_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
rib_right = s3d.at(s3d.box("rib right", RIB_THICKNESS, INNER_WIDTH, RIB_HEIGHT), x=RIB_SPACING, z=-RIB_HEIGHT)
base = s3d.join(base, rib_left, rib_middle, rib_right)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))