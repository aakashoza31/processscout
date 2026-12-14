import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 12.0
FRAME_WALL_THICKNESS = 4.0
HOLE_DIAMETER = 16.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 3.0

frame_inner_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
frame_inner_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS
cavity_depth = FRAME_HEIGHT - 0.01
cavity_floor_z = BASE_THICKNESS + FRAME_HEIGHT - cavity_depth

result = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_LENGTH, RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(result, rib)
frame = s3d.at(s3d.box("frame", FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(result, frame)
s3d.pocket(result, s3d.rect(frame_inner_length, frame_inner_width), depth=cavity_depth, on=result.face("top"))
s3d.hole(result, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
s3d.chamfer(result, CHAMFER_SIZE, edges="all", angle=60)