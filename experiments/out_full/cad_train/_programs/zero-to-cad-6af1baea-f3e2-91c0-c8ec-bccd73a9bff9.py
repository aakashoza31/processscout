import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 12.0
FRAME_WALL_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
TRIANGLE_SIDE = 30.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.8

inner_frame_length = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
inner_frame_width = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS
inner_frame_cut_height = FRAME_HEIGHT + 0.02
tri_height = TRIANGLE_SIDE * math.sqrt(3) / 2

base = s3d.box("base plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.at(s3d.box("frame", FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
opening = s3d.at(s3d.box("frame opening", inner_frame_length, inner_frame_width, inner_frame_cut_height), z=BASE_THICKNESS)
s3d.cut(frame, opening)
s3d.join(base, frame)
rib = s3d.at(s3d.box("rib", FRAME_OUTER_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=[(0, 2 * tri_height / 3), (-TRIANGLE_SIDE / 2, -tri_height / 3), (TRIANGLE_SIDE / 2, -tri_height / 3)])
s3d.chamfer(base, CHAMFER_SIZE, edges=["side", "hole.top"])