import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 10.0
FRAME_WALL = 3.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_DEPTH = 2.5
CHAMFER_SIZE = 0.5

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.at(s3d.box("frame", FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(FRAME_OUTER_LENGTH - 2 * FRAME_WALL, FRAME_OUTER_WIDTH - 2 * FRAME_WALL), depth=FRAME_HEIGHT, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, edges="side")

hole_x = FRAME_OUTER_LENGTH / 2 - FRAME_WALL
hole_y = FRAME_OUTER_WIDTH / 2 - FRAME_WALL
hole_positions = [(-hole_x, -hole_y), (-hole_x, hole_y), (hole_x, -hole_y), (hole_x, hole_y), (0, -hole_y), (0, hole_y), (-hole_x, 0), (hole_x, 0)]
s3d.hole(base, HOLE_DIAMETER, on=hole_positions)
s3d.hole(base, HOLE_DIAMETER, on=hole_positions, depth=COUNTERSINK_DEPTH, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
