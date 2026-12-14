import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_WALL = 4.0
FRAME_HEIGHT = 8.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 3.0
THROUGH_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.8

frame_outer_x = BASE_LENGTH - 2 * FRAME_WALL
frame_outer_y = BASE_WIDTH - 2 * FRAME_WALL
frame_inner_x = frame_outer_x - 2 * FRAME_WALL
frame_inner_y = frame_outer_y - 2 * FRAME_WALL
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.at(s3d.box("frame", frame_outer_x, frame_outer_y, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
s3d.pocket(base, s3d.rect(frame_inner_x, frame_inner_y), depth=FRAME_HEIGHT, on=base.face("top"))
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=[(-30.0, 0.0), (30.0, 0.0)])
s3d.hole(base, THROUGH_HOLE_DIAMETER, on=[(frame_outer_x / 2, frame_outer_y / 2), (frame_outer_x / 2, -frame_outer_y / 2), (-frame_outer_x / 2, frame_outer_y / 2), (-frame_outer_x / 2, -frame_outer_y / 2)])