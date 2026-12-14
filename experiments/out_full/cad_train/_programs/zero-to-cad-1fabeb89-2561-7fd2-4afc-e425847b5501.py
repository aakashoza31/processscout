import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_SIZE = 70.0
FRAME_INNER_SIZE = 50.0
FRAME_HEIGHT = 10.0
INNER_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_MARGIN = 5.0

part = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=INNER_FILLET_RADIUS), BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER_SIZE, FRAME_OUTER_SIZE), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, frame)
s3d.pocket(part, s3d.rect(FRAME_INNER_SIZE, FRAME_INNER_SIZE, r=INNER_FILLET_RADIUS), depth=BASE_THICKNESS + FRAME_HEIGHT, on=part.face("top"))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
hole_offset = FRAME_OUTER_SIZE / 2 - HOLE_MARGIN
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_offset, 2 * hole_offset))